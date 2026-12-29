# رسايلي (Rasayli)

An unofficial Telegram client for iPhone, built from [Telegram-iOS](https://github.com/TelegramMessenger/Telegram-iOS)
with one feature added: a message's text can be changed on this device only. A changed message always carries the
label «معدّلة محليًا», and its original text can be restored. Nothing is sent to the server.

- `local-edit.patch`: every change to Telegram's source. Same licence as Telegram-iOS.
- `sign_profiles.py`: self-signed profiles for the build (TrollStore signs the app again on install).
- `.github/workflows/build.yml`: builds `Rasayli.ipa`. Needs the repository secrets `API_ID` and `API_HASH`
  from https://my.telegram.org.
