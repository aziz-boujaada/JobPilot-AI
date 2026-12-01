
# Google OAuth2 Configuration Guide

This guide explains how to connect Gmail and Google Sheets
to your self-hosted JobPilot AI instance.

Each user must configure their own Google credentials.

You do not need a public domain or an SSL certificate
for the default localhost installation.

## 1. Create a Google Cloud Project

1. Open https://console.cloud.google.com/
2. Sign in with your Google account.
3. Click the project selector at the top.
4. Click New Project.
5. Enter the following project name:

   JobPilot AI

6. Click Create.
7. Select the newly created project.

Direct link:
https://console.cloud.google.com/projectcreate

## 2. Enable the Required APIs

Open the Google Cloud API Library:

https://console.cloud.google.com/apis/library

Search for and enable these three APIs:

### Gmail API

https://console.cloud.google.com/apis/library/gmail.googleapis.com

Click Enable.

This API allows JobPilot AI to send application emails
with PDF attachments.

### Google Sheets API

https://console.cloud.google.com/apis/library/sheets.googleapis.com

Click Enable.

This API allows JobPilot AI to record applications
in your tracking spreadsheet.

### Google Drive API

https://console.cloud.google.com/apis/library/drive.googleapis.com

Click Enable.

This API allows n8n to discover and select
your Google Sheets documents.

Make sure all three APIs are enabled
in the same Google Cloud project.

## 3. Configure the OAuth Consent Screen

Open:

https://console.cloud.google.com/auth/overview

Click Get Started.

### App Information

- App name: JobPilot AI
- User support email: Your Google email address

Click Next.

### Audience

Select External if you are using
a personal Google account.

Click Next.

### Contact Information

Enter your email address.

Accept the Google User Data Policy
and complete the configuration.

## 4. Add Yourself as a Test User

This step is important.

Open:

https://console.cloud.google.com/auth/audience

1. Locate the Test users section.
2. Click Add users.
3. Enter the Google email address you want to connect.
4. Click Save.

If you skip this step, Google may reject
the authentication request while the app is in Testing mode.

For personal local use, you can start in Testing mode.

Note that refresh tokens for External applications
in Testing mode generally expire after seven days
when Gmail or Sheets permissions are requested.

You may need to reconnect your credentials in n8n.

## 5. Create OAuth2 Client Credentials

Before creating the OAuth client, open n8n:

http://localhost:5678

1. Open the imported JobPilot AI workflow.
2. Open the Gmail node.
3. Open the credential selector.
4. Click Create new credential.
5. Locate and copy the OAuth Redirect URL.

For the default JobPilot AI installation, it should
look like this:

http://localhost:5678/rest/oauth2-credential/callback

Always use the exact URL displayed by your n8n instance.

Now return to Google Cloud:

https://console.cloud.google.com/auth/clients

1. Click Create client.
2. Select Web application as the application type.
3. Set the name to JobPilot AI - n8n.
4. Locate Authorized redirect URIs.
5. Click Add URI.
6. Paste the OAuth Redirect URL copied from n8n.
7. Click Create.

Google will generate:

- Client ID
- Client Secret

Keep both values available for the next steps.

Do not share your Client Secret publicly.

The same OAuth client can be used for Gmail and
Google Sheets in this local installation.

If the Google Sheets credential displays a different
redirect URL, register that URL as well.

## 6. Connect Gmail to n8n

Open your JobPilot AI workflow.

Locate the Gmail node named Send a message.

Under Credential to connect with,
select Create new credential.

Use the Gmail OAuth2 credential type.

Enter the values obtained from Google Cloud:

| Field | Value |
|---|---|
| Client ID | Your Google OAuth Client ID |
| Client Secret | Your Google OAuth Client Secret |

Click Sign in with Google.

1. Select the Google account added as a test user.
2. Review the requested permissions.
3. Approve the authorization if you trust
   your own OAuth application.
4. Return to n8n.
5. Save the credential.

The credential should now indicate a successful connection.

### Gmail Node Configuration

The imported workflow already contains
the necessary Gmail expressions.

Verify the following settings:

| Parameter | Value |
|---|---|
| Resource | Message |
| Operation | Send |
| Email Type | Text |
| Attachment Field Name | pdf |
| Append n8n Attribution | Disabled |

The recipient, subject, email body, and sender name
are generated dynamically by JobPilot AI.

Do not replace these expressions with fixed values.

Gmail must remain connected to the approved branch
of the human validation step.

## 7. Create the Tracking Spreadsheet

Open:

https://sheets.google.com/

1. Create a blank spreadsheet.
2. Name it JobPilot Tracking.
3. Rename the first sheet to Candidatures.

Add the following headers to the first row:

| Entreprise | Poste | Email | Matching | Date envoi | Statut | Message ID | Thread ID | Date relance |
|---|---|---|---|---|---|---|---|---|

Keep the column names exactly as shown.

The imported workflow uses these names
to map application data.

## 8. Connect Google Sheets to n8n

Return to your JobPilot AI workflow.

Locate the Google Sheets node named Append row in sheet.

Under Credential to connect with:

1. Click Create new credential.
2. Select Google Sheets OAuth2 API.
3. Enter your Google OAuth Client ID.
4. Enter your Google OAuth Client Secret.
5. Click Sign in with Google.
6. Select your authorized Google account.
7. Review and grant the requested permissions.
8. Save the credential.

### Google Sheets Node Configuration

Configure the node using the following values:

| Parameter | Value |
|---|---|
| Resource | Sheet Within Document |
| Operation | Append Row |
| Document | JobPilot Tracking |
| Sheet | Candidatures |
| Mapping Column Mode | Map Each Column Manually |

Select your own spreadsheet from the document list.

If the document does not appear, verify that the
Google Drive API is enabled and the connected
Google account has access to the spreadsheet.

After selecting the spreadsheet and sheet,
verify that all nine columns are correctly mapped.

The following mappings use the Generate CV node
from the imported JobPilot AI workflow:

| Column | Expression |
|---|---|
| Entreprise | {{ $('Generate CV').first().json.company }} |
| Poste | {{ $('Generate CV').first().json.job_title }} |
| Email | {{ $('Generate CV').first().json.recruiter_email }} |
| Matching | {{ $('Generate CV').first().json.matching_score }} |
| Date envoi | {{ $now.toFormat('yyyy-MM-dd HH:mm:ss') }} |
| Statut | Envoye |
| Message ID | {{ $json.id }} |
| Thread ID | {{ $json.threadId }} |
| Date relance | {{ $now.plus({ days: $('Generate CV').first().json.follow_up_days }).toISODate() }} |

The Google Sheets node must execute only after
a successful Gmail operation.

Save the workflow.

## 9. Test the Integration

Before testing, configure your candidate profile
and Groq API credential.

Use a fictional job description and a test recipient
email address that you control.

The test recipient must be different from the email
defined in the candidate profile.

Reserved example.com addresses will be blocked.

### Test 1: Reject an Application

1. Open the workflow chat.
2. Submit a test job description.
3. Wait for the application review.
4. Click Annuler.

Expected result:

- The CV is generated.
- No email is sent.
- No row is added to Google Sheets.

### Test 2: Approve an Application

1. Submit another test job description.
2. Review the generated application.
3. Click Envoyer la candidature.

Expected result:

- Gmail sends the application to your test address.
- The email contains the generated PDF.
- Google Sheets receives a new row.
- The chat displays a success message.

Verify the result in your inbox and spreadsheet.

## 10. Troubleshooting

### Error 403: Access Denied

Possible causes:

- Your Google account is not registered as a test user.
- You selected the wrong Google account.
- Your organization restricts OAuth access.

Verify the Audience section of Google Auth Platform.

### Error: redirect_uri_mismatch

The registered OAuth redirect URI does not match
the URL used by n8n.

Copy the OAuth Redirect URL directly from the
n8n credential configuration and update the
Authorized redirect URIs in Google Cloud.

The protocol, hostname, port and path must match.

### Error: invalid_client

Verify your Client ID and Client Secret.

Make sure both values belong to the same OAuth client.

Check for accidental spaces.

### Error: API has not been enabled

Open the Google Cloud API Library and enable:

- Gmail API
- Google Sheets API
- Google Drive API

Verify that you are using the correct Cloud project.

### Google Sheets document not found

Verify that:

- Google Drive API is enabled.
- Google Sheets API is enabled.
- The connected Google account owns or has access
  to the spreadsheet.
- The spreadsheet and sheet are correctly selected.

### Column mapping errors

Verify the header names in the first row
of your Candidatures sheet.

Refresh or reselect the spreadsheet and sheet
inside the Google Sheets node.

Restore the field mappings if necessary.

### Credentials stop working after seven days

External OAuth applications in Testing mode
may receive short-lived refresh tokens.

Reconnect your Google credentials from n8n.

For longer-term use, review Google's publishing
and verification requirements before changing
the application's publishing status.

### Google hasn't verified this app

For a personal OAuth application in Testing mode,
make sure your account is registered as a test user.

Only authorize applications you own or trust.

Do not bypass security warnings for unknown applications.

## 11. Security Best Practices

Never commit the following to GitHub:

- Google Client Secrets
- OAuth access tokens
- OAuth refresh tokens
- Exported credential files
- Personal candidate configurations
- Personal spreadsheet identifiers

Store credentials inside your local n8n instance.

Do not publish an unprotected n8n instance
on the public Internet.

Review every application before approving its delivery.

## Official Documentation

- n8n Google OAuth2:
  https://docs.n8n.io/integrations/builtin/credentials/google/oauth-single-service/

- Google OAuth Consent:
  https://developers.google.com/workspace/guides/configure-oauth-consent

- Gmail API:
  https://developers.google.com/gmail/api

- Google Sheets API:
  https://developers.google.com/workspace/sheets/api

---

JobPilot AI - Google Integration Guide
