---
title: アドネットワーク向けポストバックのトラブルシューティング
metadata:
  keywords:
    - Postback
    - Ad Networks
    - Partners
    - Mobile Attribution
table_of_contents: false
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Mobile Attribution
    - Ad Networks
  created_at: '2022-07-07T15:16:00Z'
  edited_at: '2026-11-12T12:04:26Z'
  id: 7466104144145
  locale: ja
  section: Receive data
  section_id: 6551235995281
  url: https://support.appsflyer.com/hc/ja/articles/7466104144145
---
> **概要：** ポストバックを受信できない場合は、以下の対処方法を確認してください。

| **問題** | **対処方法** |
| --- | --- |
| <span id="i-dont-see-my-advertisers-app-under-my-apps"></span>**マイアプリ**に広告主のアプリが表示されない | <ul><li>上部メニューの**マイアプリ**に広告主のアプリが表示されない場合は、広告主に連絡し、<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#アドネットワークの権限">必要な権限を付与</Anchor>してもらってください。</li><li><Anchor target="_blank" href="/marketers/ja/docs/partner-activation-deactivation#パートナー連携の有効化"><strong>［パートナーを有効にする］</strong>の切り替えがオンになっていることを確認してください</Anchor>。</li></ul>**注意：** 本番環境のアプリでテストする場合は、<Anchor target="_blank" href="/marketers/ja/docs/registering-test-devices">こちらの手順</Anchor>に従ってテストデバイスを登録してください。 |
| <span id="im-not-receiving-install-postbacks"></span>インストールポストバックを受信できない | <ul><li>アプリのインストールが発生していなければ、インストールポストバックは表示されません。  アプリのインストールがアトリビューションされているか確認します。**設定** > **マイアプリ** > ［対象のアプリを選択］ > <Anchor target="_blank" href="/partners/ja/docs/integrated-partners-dashboard">**概要**</Anchor>の順に開いてください。</li></ul> |
| <span id="im-not-receiving-inapp-event-postbacks"></span>アプリ内イベントポストバックを受信できない | <ul><li><Anchor target="_blank" href="/marketers/ja/docs/in-app-event-postback-configuration">イベントが正しくマッピングされている</Anchor>ことを、連携タブの**アプリ内イベントポストバック**セクションで確認してください。</li></ul>**注意：** イベント名は大文字と小文字が区別されます。サーバー間連携／SDKで送信されるイベント名と同じ名前でマッピングしてください。 |
| <span id="im-not-receiving-both-install-and-inapp-event-postbacks"></span>インストールポストバックとアプリ内イベントポストバックの両方を受信できない | <ul><li>アプリのインストールが発生していなければ、インストールポストバックは表示されません。アプリのインストールがアトリビューションされているか確認してください。**設定** > **マイアプリ** > ［対象のアプリを選択］ > <Anchor target="_blank" href="/partners/ja/docs/integrated-partners-dashboard">**概要**</Anchor>の順に開きます。</li><li>インストール／アプリ内イベントのポストバックレポートで、以下のフィールドを確認してください。<ul><li>**Postback URL**：実際に送信されたポストバック。テンプレートに必要な値が欠けていないことを確認してください。</li><li>**Postback HTTP Response Code**：AppsFlyerがパートナーのサーバーから受信したレスポンスコード。 HTTPレスポンスコードを確認してください。 2XX以外の場合は、パートナー側のサーバー設定を確認してください。</li><li>**Original URL**：対象のインストール／イベントについて、AppsFlyerが受信したクリック／インプレッションのURL。アトリビューションリンクに必要な情報がすべて含まれているか確認してください。リンクに含まれていないデータは、ポストバックで返すこともできません。</li></ul></li><li><strong>高プライバシーモード（AP）</strong>の設定を確認してください。有効になっている場合、<Anchor target="_blank" href="/partners/ja/docs/advanced-privacy-guide-postback-macros-for-ad-networks">同意していないiOS 14.5以降のユーザーのユーザーレベルデータ</Anchor>は、ポストバックに含まれません。<ul><li>連携設定で高プライバシーモード（AP）用のポストバックを定義していない状態で、広告主がAPを有効にすると、同意していないiOSユーザーのポストバックは送信されません。</li></ul></li><li><Anchor target="_blank" href="/marketers/ja/docs/in-app-event-postback-configuration#アプリ内イベントのポストバック期間">ポストバックウィンドウ</Anchor>の設定を確認してください。設定した期間を過ぎると、ポストバックは送信されません。</li><li><Anchor target="_blank" href="/marketers/ja/docs/in-app-event-postback-configuration#条件付きアプリ内イベントポストバック">条件付きポストバック</Anchor>が設定されているか確認してください。</li><li><Anchor target="_blank" href="/partners/ja/docs/rejected-attribution-postbacks-to-integrated-partners">トラフィックがブロックされていないか</Anchor>確認します。**ブロックされたインストールのポストバック**レポートをダウンロードして確認してください。</li></ul> |

<div id="see-also" />

> 📄 **関連記事**
>
> * <Anchor target="_blank" href="/marketers/ja/docs/postback-troubleshooting-for-advertisers">広告主向けポストバックのトラブルシューティング</Anchor>
> * <Anchor target="_blank" href="/marketers/ja/docs/in-app-event-postback-configuration">アプリ内イベントポストバックの設定</Anchor>

<div data-zendesk-anchors="h_01HDP4JFM42RZNBGM9TTD5SRP0=%E9%96%A2%E9%80%A3%E8%A8%98%E4%BA%8B" />
