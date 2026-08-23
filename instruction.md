<div align="center">
  <h1>YouTube upload setup</h1>
  <p><strong>English</strong> · <a href="instruction_RU.md">Русский</a></p>
</div>

ReelsMakerPro needs your own Google OAuth desktop client to upload videos to a YouTube channel. Creating the client is free. Your Google password is never shared with ReelsMakerPro; authorization takes place in the system browser through OAuth 2.0.

> [!CAUTION]
> Never publish or commit the downloaded client secrets JSON file, OAuth tokens, or files from `config/credentials/`. The repository already excludes `config/` from Git.

## 1. Create or select a Google Cloud project

1. Open the [Google Cloud Console](https://console.cloud.google.com/).
2. Sign in with the Google account associated with your YouTube channel.
3. Open the project selector at the top of the page.
4. Select an existing project or choose **New project**, enter a name such as `ReelsMakerPro Uploader`, and create it.

## 2. Enable YouTube Data API v3

1. Make sure the correct project is selected.
2. Open **APIs & Services → Library**.
3. Search for **YouTube Data API v3**.
4. Open it and select **Enable**.

Google's current overview of this requirement is available in the [YouTube Data API getting-started guide](https://developers.google.com/youtube/v3/getting-started).

## 3. Configure the OAuth consent screen

Depending on the current Google Cloud interface, this section may appear as **Google Auth Platform** or **APIs & Services → OAuth consent screen**.

1. Open **Google Auth Platform** and select **Get started** if the project has not been configured yet.
2. Enter an application name such as `ReelsMakerPro Uploader`.
3. Select your email for **User support email** and enter a **Developer contact email**.
4. Choose the audience:
   - **External** for a normal personal Google account;
   - **Internal** only when the project belongs to a Google Workspace organization and every user is inside that organization.
5. Finish creating the app configuration.
6. Open **Data Access**, choose **Add or remove scopes**, and add the YouTube scope used by ReelsMakerPro:

   ```text
   https://www.googleapis.com/auth/youtube
   ```

7. If the publishing status is **Testing**, open **Audience → Test users** and add the Google account that will upload videos.

Testing-mode authorizations can expire after seven days. If Google asks you to sign in again later, repeat the authorization from ReelsMakerPro. See Google's [test-user documentation](https://support.google.com/cloud/answer/15549945).

## 4. Create a desktop OAuth client

1. Open **Google Auth Platform → Clients**. In the older interface, use **APIs & Services → Credentials**.
2. Select **Create client** or **Create credentials → OAuth client ID**.
3. Choose **Desktop app** as the application type.
4. Enter a recognizable name and create the client.
5. Download the JSON file. Its name usually starts with `client_secret_`.

Use an OAuth client ID, not a regular API key. Uploading to a channel requires access to private user data and therefore OAuth authorization. Google describes this distinction in its [authorization credentials guide](https://developers.google.com/youtube/registering_an_application).

## 5. Place the client secrets file

Create this structure next to the EXE, or in the repository root when running from source:

```text
config/
└── client_secrets/
    └── client_secret_....json
```

Only one client secrets JSON file should be present in `config/client_secrets/`.

## 6. Connect the account

1. Start ReelsMakerPro.
2. Open the **YouTube Upload** section.
3. Add an account and complete authorization in the browser window that opens.
4. Review the requested access and allow it only if the project and application name match the client you created.

After authorization, ReelsMakerPro stores the OAuth credentials locally in `config/credentials/` and can upload videos without asking for your Google password.

## Troubleshooting

- **Access blocked or app not verified:** confirm that the account is listed under **Audience → Test users**.
- **YouTube API has not been used:** verify that **YouTube Data API v3** is enabled in the selected project.
- **No client secrets file found:** confirm the exact `config/client_secrets/*.json` structure and start the application from the same directory.
- **Wrong Google account:** remove the account from ReelsMakerPro and authorize again with the account that owns the channel.
- **Authorization expired:** testing-mode authorization may expire after seven days; connect the account again.

For application-specific problems, use the repository's [support options](SUPPORT.md). Do not attach credential files or tokens to public issues.
