---
title: 2要素認証（2FA）の設定と利用
metadata:
  keywords:
    - Marketers
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Marketers
    - Mobile Attribution
  created_at: '2025-12-04T09:21:41Z'
  edited_at: '2026-11-12T12:07:05Z'
  id: 41585422141585
  locale: ja
  section: Ad network onboarding
  section_id: 6551058566033
  url: https://support.appsflyer.com/hc/ja/articles/41585422141585
---
> **概要：** 2要素認証（2FA）を使うと、ログイン時のセキュリティをさらに強化できます。アカウントユーザーのログイン情報に加え、Google AuthenticatorまたはMicrosoft Authenticatorで認証します。

<div id="intro" />

## はじめに

<div id="note" />

> 📘 **注意**
>
> AppsFlyerにアクセスするすべての人が、自分専用のユーザーアカウントを持つ必要があります。ログイン情報は共有できません。2FAはユーザーごとに設定する必要があります。アカウントにユーザーを追加する場合は、ユーザー管理画面で必要なユーザーを作成してください。詳しくは、<Anchor target="_blank" href="/partners/ja/docs/user-management-for-agencies">ユーザー管理</Anchor>を参照してください。

* AppsFlyerでは2FAが必須です。
* 2FAは、**Google AuthenticatorまたはMicrosoft Authenticator**で設定する必要があります。

<div id="important" />

> 🚧 **重要！**
>
> 2FAの設定後は、認証アプリを削除しないでください。削除するとAppsFlyerとの連携が失われ、ログインできなくなります。

<div id="firsttime-setup" />

<Accordion title="初回設定">

<div id="new-account-user" />

#### **新規アカウントユーザーの場合**

1. メールに記載された手順に沿って、パスワードを作成します。
2. **AppsFlyer**にログインすると、2FAの設定画面に移動します。
3. 2FAを設定します。
   * **Google AuthenticatorまたはMicrosoft Authenticator**をダウンロードします。
   * QRコードをスキャンします。
   * **Google AuthenticatorまたはMicrosoft Authenticator**に表示される確認コードを入力します。
   * <strong>［Verify（確認）］</strong>をクリックすると、<strong>［My apps（マイアプリ）］</strong>画面に移動します。

<div id="existing-account-users" />

#### **既存のアカウントユーザーの場合**

1. ユーザー名とパスワードで**AppsFlyer**にログインすると、2FAの設定画面に移動します。
2. 2FAを設定します。
   * **Google AuthenticatorまたはMicrosoft Authenticator**をダウンロードします。
   * QRコードをスキャンします。
   * **Google AuthenticatorまたはMicrosoft Authenticator**に表示される確認コードを入力します。
   * <strong>［Verify（確認）］</strong>をクリックすると、<strong>［My apps（マイアプリ）］</strong>画面に移動します。

</Accordion>

<div id="ongoing-use" />

<Accordion title="設定後のログイン">

**設定後は、以下の手順でログインします。**

1. ユーザー名とパスワードで**AppsFlyer**にログインすると、2FAのログイン画面に移動します。
2. スマートフォンで**Google AuthenticatorまたはMicrosoft Authenticator**を開き、確認コードを確認します。
3. 2FA画面にコードを入力します。
4. <strong>［Verify（確認）］</strong>をクリックすると、<strong>［My apps（マイアプリ）］</strong>画面に移動します。

</Accordion>

<div id="reset-a-users-2fa" />

<Accordion title="ユーザーの2FAのリセット">

<Embed title="2要素認証（2FA）の設定と利用" typeOfEmbed="youtube" url="https://www.youtube.com/embed/15sYaqz89ys" providerUrl="https://www.youtube.com" />

自分の2FAをリセットする場合は、管理者に依頼してください。管理者は、以下の手順を実行します。

注意：アカウント所有者は、[以下の手順](/docs/implementing-and-using-2fa-login-partners#アカウント所有者が自分の2faをリセットする場合)で自分の2FAをリセットできます。

<div id="for-an-admin-resetting-a-users-2fa" />

#### **管理者がユーザーの2FAをリセットする場合**

1. メニューバーで、メールアドレスのドロップダウンメニューをクリックします。
2. <strong>［User management（ユーザー管理）］</strong>を選択します。
3. <strong>［Users（ユーザー）］</strong>タブで、対象ユーザーの行の右端にあるメニューをクリックします。
4. メニューから<strong>［Reset 2FA（2FAをリセット）］</strong>を選択します。

<div id="for-an-account-owner-resetting-their-own-2fa" />

#### **アカウント所有者が自分の2FAをリセットする場合**

1. 2FAのログイン画面で、<strong>［Click here to start the reset process（こちらをクリックしてリセットを開始）］</strong>をクリックします。
2. コードと新しい2FAログイン画面へのリンクが記載されたメールが届きます。
3. メールのコードをコピーし、メール内のリンクをクリックします。
4. 2FAの設定画面でコードを入力します。
5. [こちら](/docs/implementing-and-using-2fa-login-partners#既存のアカウントユーザーの場合)の手順に沿って、新しい2FAを設定します。

</Accordion>

<div id="traits-and-limitations" />

<Accordion title="仕様と制限事項">

| 項目 | 説明 |
| --- | --- |
| AppsFlyerのアプリ | 2FAを有効にすると、AppsFlyerのアプリである**My Device ID by AppsFlyer**と**AppsFlyer**は、どちらも利用できません。テストデバイスの登録は、<Anchor target="_blank" href="/marketers/ja/docs/registering-test-devices">こちら</Anchor>の方法で行ってください。 |

</Accordion>

<div data-zendesk-anchors="highlights=%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB h_01HEHRKE8PY64KWVSSFR6T4F1Z=%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB h_01KBVXP9J12428VNPQAG7N2B52=%E6%B3%A8%E6%84%8F h_01KBVXHY4VHJG6CJWHFTVK4644=%E9%87%8D%E8%A6%81 h_01HEHRKE8QQTX3Y9ZY1HZ6GBAG=firsttime-setup new-account-user=%E6%96%B0%E8%A6%8F%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E5%A0%B4%E5%90%88 h_01KBMCFPDWRBF5NPKWF3JSHBS4=%E6%96%B0%E8%A6%8F%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E5%A0%B4%E5%90%88 existing-account-users=%E6%97%A2%E5%AD%98%E3%81%AE%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E5%A0%B4%E5%90%88 h_01KBMCFSS5ACAB5T6SAJ2ETNGC=%E6%97%A2%E5%AD%98%E3%81%AE%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E5%A0%B4%E5%90%88 h_01HEHRKE8QHWHCMNB5M7S5YVYJ=ongoing-use h_01KBMBVZX1N60YJKTJRAN66DY7=reset-a-users-2fa for-an-admin-resetting-a-users-2fa=%E7%AE%A1%E7%90%86%E8%80%85%E3%81%8C%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE2fa%E3%82%92%E3%83%AA%E3%82%BB%E3%83%83%E3%83%88%E3%81%99%E3%82%8B%E5%A0%B4%E5%90%88 h_01KBMCSYNWA41JAP498F19JQKZ=%E7%AE%A1%E7%90%86%E8%80%85%E3%81%8C%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE2fa%E3%82%92%E3%83%AA%E3%82%BB%E3%83%83%E3%83%88%E3%81%99%E3%82%8B%E5%A0%B4%E5%90%88 for-an-account-owner-resetting-their-own-2fa=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E6%89%80%E6%9C%89%E8%80%85%E3%81%8C%E8%87%AA%E5%88%86%E3%81%AE2fa%E3%82%92%E3%83%AA%E3%82%BB%E3%83%83%E3%83%88%E3%81%99%E3%82%8B%E5%A0%B4%E5%90%88 h_01KBMCVPFMZAC6Z05SNW3CEHQ4=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E6%89%80%E6%9C%89%E8%80%85%E3%81%8C%E8%87%AA%E5%88%86%E3%81%AE2fa%E3%82%92%E3%83%AA%E3%82%BB%E3%83%83%E3%83%88%E3%81%99%E3%82%8B%E5%A0%B4%E5%90%88 h_01KBVY16MN92WV0TC81QBWCNW4=traits-and-limitations" />
