# رسايلي (Rasayli)

An unofficial Telegram client for iPhone, built from [Telegram-iOS](https://github.com/TelegramMessenger/Telegram-iOS)
with an «ميزات» (Features) section in Settings.

**Local edit**, which can be switched off there: a message's text can be changed on this device only. A changed message always carries the
label «معدّلة محليًا», and its original text can be restored. Nothing is sent to the server.
Its script (`edit(text, original)`, and the names shown in the menu) can be changed there; the label is not part of it.

**Your own features**: a JavaScript `function run(text)` pasted there appears in every message's menu. It gets the message's text,
and what it returns is shown in an alert; it cannot change the chat, send anything or reach the network.

- `local-edit.patch` (Telegram 13.5), `local-edit-13.0.patch` and `local-edit-12.9.2.patch`: every change to Telegram's source. Same licence as Telegram-iOS.
- `sign_profiles.py`: self-signed profiles for the build (TrollStore signs the app again on install).
- `.github/workflows/build.yml` and `build-13.yml`, `build-12.yml`: build `Rasayli.ipa`. Need the repository secrets `API_ID` and `API_HASH`
  from https://my.telegram.org.
