"""Makes self-signed provisioning profiles for our own bundle id from the ones in Telegram's fake-codesigning folder.

Those are for Telegram's bundle id and expired on 2026-10-30. TrollStore signs the app again when it installs it, so
the profiles only have to satisfy the build.

Usage: sign_profiles.py <fake-codesigning directory> <output directory> <bundle id>
"""
import datetime
import os
import plistlib
import shutil
import subprocess
import sys
import tempfile

OLD_BUNDLE_ID = 'ph.telegra.Telegraph'


def openssl(arguments, data=None):
    return subprocess.run(['openssl'] + arguments, input=data, stdout=subprocess.PIPE, stderr=subprocess.PIPE)


def read_identity(p12_path):
    # OpenSSL 3 and later read this old p12 only with -legacy; LibreSSL does not know the option.
    for extra in ([], ['-legacy']):
        result = openssl(['pkcs12', '-in', p12_path, '-passin', 'pass:', '-nodes'] + extra)
        if result.returncode == 0 and b'PRIVATE KEY' in result.stdout:
            return result.stdout
    sys.exit('Could not read {}: {}'.format(p12_path, result.stderr.decode(errors='replace')))


def rename(value, bundle_id):
    if isinstance(value, str):
        return value.replace(OLD_BUNDLE_ID, bundle_id)
    if isinstance(value, list):
        return [rename(item, bundle_id) for item in value]
    if isinstance(value, dict):
        return {key: rename(item, bundle_id) for key, item in value.items()}
    return value


def main(source, output, bundle_id):
    os.makedirs(output + '/profiles', exist_ok=True)
    shutil.copytree(source + '/certs', output + '/certs', dirs_exist_ok=True)
    with tempfile.TemporaryDirectory() as temp:
        identity = os.path.join(temp, 'identity.pem')
        with open(identity, 'wb') as file:
            file.write(read_identity(source + '/certs/SelfSigned.p12'))
        for name in sorted(os.listdir(source + '/profiles')):
            if not name.endswith('.mobileprovision'):
                continue
            result = openssl(['smime', '-inform', 'der', '-verify', '-noverify', '-in', source + '/profiles/' + name])
            if result.returncode != 0:
                sys.exit('Could not read {}: {}'.format(name, result.stderr.decode(errors='replace')))
            profile = rename(plistlib.loads(result.stdout), bundle_id)
            now = datetime.datetime.now(datetime.timezone.utc).replace(tzinfo=None, microsecond=0)
            profile['CreationDate'] = now - datetime.timedelta(days=1)
            profile['ExpirationDate'] = now + datetime.timedelta(days=365)
            profile['TimeToLive'] = 366
            # Apple's own signed copy of the profile, which would still name the old bundle id.
            profile.pop('DER-Encoded-Profile', None)
            result = openssl(['smime', '-sign', '-nodetach', '-binary', '-outform', 'der', '-signer', identity, '-inkey', identity], plistlib.dumps(profile))
            if result.returncode != 0:
                sys.exit('Could not sign {}: {}'.format(name, result.stderr.decode(errors='replace')))
            with open(output + '/profiles/' + name, 'wb') as file:
                file.write(result.stdout)
            print(name, profile['Entitlements']['application-identifier'], profile['ExpirationDate'])


if __name__ == '__main__':
    main(*sys.argv[1:])
