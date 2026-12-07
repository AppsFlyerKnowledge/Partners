---
title: アドネットワーク向けiOS連携テスト
metadata:
  keywords:
    - Ad Networks
    - Partners
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Mobile Attribution
    - Ad Networks
  created_at: '2020-12-16T11:39:36Z'
  edited_at: '2026-11-12T12:06:46Z'
  id: 360016588278
  locale: ja
  section: Ad network integration testing
  section_id: 6551070667537
  url: https://support.appsflyer.com/hc/ja/articles/360016588278
---
> **概要：** AppsFlyer Partner Integrationsアプリで通常のポストバックと高プライバシーモード（AP）のポストバックを発生させ、AppsFlyerとのiOS連携をテストします。

<div id="ios-integration-testing" />

## iOS連携テスト

テストでは、以下を行います。

* iOS版のAppsFlyer Partner Integrationsアプリを使い、テスト用にアプリをインストールし、購入のアプリ内イベントを発生させます。これにより、指定したエンドポイントにポストバックが送信されます。ログインと登録のアプリ内イベントもテストできます。
* ポストバックを受信したら、自社システムに取り込み、処理できることを確認します。

<div id="testing-scope" />

### テストの範囲

広告主は、高プライバシーモード（AP）の設定で、アドネットワークと共有するデータを制御します。この設定とアプリユーザーの<Anchor target="_blank" href="/marketers/ja/docs/att-implications-ios-14-and-deprecation-of-lat">ATT</Anchor>設定の組み合わせにより、送信するポストバックの種類や、アドネットワークと共有するデータの内容が変わります。詳しくは、<Anchor target="_blank" href="/partners/ja/docs/advanced-privacy-guide-postback-macros-for-ad-networks">高プライバシーモード（AP）のポストバックガイド</Anchor>を参照してください。以下の表に、設定の組み合わせに応じたテストシナリオを示します。

各シナリオで、インストールとアプリ内イベントをテストできます。アプリ内イベントについては、<Anchor target="_blank" href="/partners/ja/docs/test-marketer-campaign-integration-with-the-ad-network#mapping-events">アプリ内イベントのマッピング</Anchor>を使い、広告主のイベントを自社のイベントに対応付けることができます。

<div id="test-scenario-combinations" />

#### テストシナリオと設定の組み合わせ

| シナリオ | 高プライバシーモード（AP）の設定 | アプリでのATT設定 | 送信されるポストバックの種類 |
| --- | --- | --- | --- |
| A | オフ | 許可 | 通常 |
| B | オン | アプリにトラッキングしないように要求 | 高プライバシーモード（AP） |

<div id="testing" />

## テストの実施

事前準備を済ませてから、以下の各セクションの手順に沿ってテストを実施してください。各テストのセクションには、結果の記録に使用できる表があります。

<div id="prerequisites" />

<Accordion title="事前準備">

テストを始める前に、以下の準備を済ませてください。

| 事前準備 |
| --- |
| <Anchor target="_blank" href="/partners/ja/docs/getting-started-onboarding-guide-for-ad-networks#パート1--連携設定とテスト">AppsFlyerとの標準の連携を完了します。</Anchor>必要に応じて、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantのウィジェット</Anchor>からAppsFlyerにお問い合わせください。 |
| <Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks#高プライバシーモードapとskanのポストバック">AppsFlyerとの高プライバシーモード（AP）の連携を完了します。</Anchor>必要に応じて、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantのウィジェット</Anchor>からAppsFlyerにお問い合わせください。 |
| <Anchor target="_blank" href="/partners/ja/docs/turn-on-test-app-integration-for-ad-networks">iOSテストアプリと自社アカウントの連携を設定します。</Anchor> |
| [テストアプリが自社アカウントに連携されていることを確認します。](/docs/ios-integration-testing-for-ad-networks#test-app-integrated-in-your-account) |
| <Anchor target="_blank" href="/partners/ja/docs/test-marketer-campaign-integration-with-the-ad-network#mapping-events">アプリ内イベントを自社のイベント名にマッピング</Anchor>します。マッピングするイベント名：`purchase`、`login`、`registration` |
| [アトリビューションリンクを準備します。](/docs/ios-integration-testing-for-ad-networks#attribution-link) |
| iOS 14.5以降のデバイスでのテスト |

</Accordion>

<div id="test-advanced-privacy-off" />

<Accordion title="高プライバシーモード（AP）がオフの場合のテスト">

**ポストバックを発生させるには、次の手順を実行します。**

1. AppsFlyer管理画面で、[［Enable Advanced Privacy（高プライバシーモードを有効にする）］](/docs/ios-integration-testing-for-ad-networks#set-advanced-privacy)をオフにします。
2. テストデバイスで、以下を行います。
   1. テストアプリがインストールされていないことを確認します。インストールされている場合は削除します。
   2. プライバシー設定で、<strong>［アプリからのトラッキング要求を許可］</strong>がオンになっていることを確認します。  

      <Image align="center" alt="PartnerIntegrationAllow.png" src="https://files.readme.io/f4ee4fdebd5e5ecda3d07a0605c901a66466b85335b7ec29e53a108fd8f09302-360015109697.png" width="201px" />
3. アトリビューションリンクをテストデバイスに送信します。
4. デバイスのブラウザーでアトリビューションリンクを開きます。  
   App Storeにリダイレクトされます。
5. アプリをダウンロードして起動します。  
   ATTの許可を求めるダイアログが表示されます。

   <Image align="center" alt="AppDialogue_us-en.png" src="https://files.readme.io/73eb2816ccb3b231646e1cf2d8697e1dfbd4714bf2b0b08532db78d359157da1-360015254318.png" />
6. <strong>［許可］</strong>をタップします。  
   <strong>［Install Data（インストールデータ）］</strong>画面が表示されます。

   <Image align="center" alt="PartnerIntegrationInstallData.png" src="https://files.readme.io/50c601ba330631ce96abcc7fd5b765b16858216eb503df2b0573f1420b58641d-360015093657.png" width="246px" />
7. <strong>［ATT Status（ATTの許可状況）］</strong>をタップします。  
   <strong>［Authorized（許可済み）］</strong>と表示されます。
8. 以下のパラメータで、アトリビューションが正しく行われたことを確認します。正しくアトリビューションされていない場合は、[トラブルシューティング](/docs/ios-integration-testing-for-ad-networks#troubleshooting)を参照してください。

   1. `install_time`：現在の時刻に近い値になっていること。時刻はUTCです。
   2. `af_status: Non-organic`：この値になっていない場合、インストールはアトリビューションされていません。
   3. `media_source`：自社のアドネットワークになっていること。
9. <strong>［In-App Event Tests（アプリ内イベントのテスト）］</strong>をタップします。

   <Image align="center" alt="AppPurchase.png" src="https://files.readme.io/d4458cd562afa693d28827a23152a038a208142360488111bc62ca55a378bc4d-360015251478.png" />
10. <strong>［Purchase Event（購入イベント）］</strong>をタップします。  
    購入イベントの確認メッセージが表示されます。
11. 以下を確認します。
    1. インストールと購入のポストバックを受信していること。
    2. イベント名が正しくマッピングされていること（アプリ内イベントをマッピングした場合）。
    3. ポストバックを自社システムに取り込み、処理できること。

<div id="advanced-privacy-offtest-results" />

#### 高プライバシーモード（AP）がオフの場合のテスト結果

| ポストバック | イベントを発生させた時刻 | 想定されるポストバックの種類 | 実際に受信したポストバック（合格 / 不合格） | ポストバックの検証（合格 / 不合格） |
| --- | --- | --- | --- | --- |
| インストール |  | 通常 |  |  |
| アプリ内イベント：購入 |  | 通常 |  |  |

</Accordion>

<div id="test-advanced-privacy-on" />

<Accordion title="高プライバシーモード（AP）がオンの場合のテスト">

**ポストバックを発生させるには、次の手順を実行します。**

1. AppsFlyer管理画面で、[［Enable Advanced Privacy（高プライバシーモードを有効にする）］](/docs/ios-integration-testing-for-ad-networks#set-advanced-privacy)をオンにします。
2. テストデバイスで、以下を行います。
   1. テストアプリがインストールされていないことを確認します。インストールされている場合は削除します。
   2. プライバシー設定で、<strong>［アプリからのトラッキング要求を許可］</strong>がオンになっていることを確認します。

      <Image align="center" alt="PartnerIntegrationAllow.png" src="https://files.readme.io/f4ee4fdebd5e5ecda3d07a0605c901a66466b85335b7ec29e53a108fd8f09302-360015109697.png" width="201px" />
3. アトリビューションリンクをテストデバイスに送信します。
4. デバイスのブラウザーでアトリビューションリンクを開きます。  
   App Storeにリダイレクトされます。
5. アプリをダウンロードして起動します。  
   ATTの許可を求めるダイアログが表示されます。

   <Image align="center" alt="AppDialogue_us-en.png" src="https://files.readme.io/73eb2816ccb3b231646e1cf2d8697e1dfbd4714bf2b0b08532db78d359157da1-360015254318.png" />
6. **［アプリにトラッキングしないように要求］をタップします。**  
   <strong>［Install Data（インストールデータ）］</strong>画面が表示されます。

   <Image align="center" alt="PartnerIntegrationInstallData.png" src="https://files.readme.io/50c601ba330631ce96abcc7fd5b765b16858216eb503df2b0573f1420b58641d-360015093657.png" width="246px" />
7. <strong>［ATT Status（ATTの許可状況）］</strong>をタップします。  
   <strong>［Denied（拒否済み）］</strong>と表示されます。
8. 記載されたパラメータで、アトリビューションが正しく行われたことを確認します。正しくアトリビューションされていない場合は、[トラブルシューティング](/docs/ios-integration-testing-for-ad-networks#troubleshooting)を参照してください。

   1. `install_time`：現在の時刻に近い値になっていること。時刻はUTCです。
   2. `af_status: Non-organic`：この値になっていない場合、インストールはアトリビューションされていません。
   3. `media_source`：自社のアドネットワークになっていること。
9. <strong>［In-App Event Tests（アプリ内イベントのテスト）］</strong>をタップします。

   <Image align="center" alt="AppPurchase.png" src="https://files.readme.io/d4458cd562afa693d28827a23152a038a208142360488111bc62ca55a378bc4d-360015251478.png" />
10. <strong>［Purchase Event（購入イベント）］</strong>をタップします。
11. 以下を確認します。
    1. インストールと購入のポストバックを受信していること。
    2. イベント名が正しくマッピングされていること（アプリ内イベントをマッピングした場合）。
    3. ポストバックを自社システムに取り込み、処理できること。

<div id="advanced-privacy-ontest-results" />

#### 高プライバシーモード（AP）がオンの場合のテスト結果

| ポストバック | イベントを発生させた時刻 | 想定されるポストバックの種類 | 実際に受信したポストバック（合格 / 不合格） | ポストバックの検証（合格 / 不合格） |
| --- | --- | --- | --- | --- |
| インストール |  | 高プライバシーモード（AP） |  |  |
| アプリ内イベント：購入 |  | 高プライバシーモード（AP） |  |  |

</Accordion>

<div id="supplementary-information-and-procedures" />

## 補足情報と手順

<div id="about-the-partner-integrations-test-app" />

<Accordion title="Partner Integrationsテストアプリについて">

Partner Integrationsアプリは、App Storeで入手できます。このアプリは、インストールとアプリ内イベントをAppsFlyerに送信します。

アプリを初めて起動すると、iOSの**トラッキングの許可を求める**ダイアログが表示されます。その後、<strong>［Install Data（インストールデータ）］</strong>画面に、AppsFlyerに記録されたコンバージョンデータが表示されます。アプリの画面を操作して、テスト用のアプリ内イベントを発生させます。

<Image align="center" alt="PartnerIntegrationInstallData.png" src="https://files.readme.io/50c601ba330631ce96abcc7fd5b765b16858216eb503df2b0573f1420b58641d-360015093657.png" width="246px" />

以下の機能を利用できます。

* **［In-App Event Tests（アプリ内イベントのテスト）］**  
  `purchase`、`login`、`registration`のアプリ内イベントを送信します。テストアプリのイベント名を自社のイベント名にマッピングすると、ポストバックに自社のイベント名が設定されます。
* **［ATT Status（ATTの許可状況）］**  
  iOSが報告する現在のATTの許可状況を、<strong>［Authorized（許可済み）］</strong>または<strong>［Denied（拒否済み）］</strong>として返します。 ATTの許可状況は、ATTの許可ダイアログでのユーザーの選択と、デバイスの<strong>［アプリからのトラッキング要求を許可］</strong>の設定によって決まります。

</Accordion>

<div id="attribution-link" />

<Accordion title="アトリビューションリンク">

以下のいずれかの方法で、AppsFlyer管理画面からアトリビューションリンクを準備します。

* AppsFlyer管理画面でリンクを生成します。
* 以下のサンプルリンクを編集します。

**管理画面でリンクを生成するには、次の手順を実行します。**

1. AppsFlyerで、<strong>［My Apps（マイアプリ）］</strong>に移動します。
2. **id1543229303**を選択します。
3. サイドメニューで<strong>［Collaborate（連携）］</strong> > <strong>［Active Integrations（有効な連携）］</strong>を選択し、自社のアドネットワークを選んで<strong>［Attribution link（アトリビューションリンク）］</strong>タブを開きます。
4. ［Attribution link（アトリビューションリンク）］タブで、表に記載されたパラメータを設定します。必要に応じて、ほかのパラメータも追加できます。 

| パラメータ | 設定値の例 | 補足 |
| --- | --- | --- |
| キャンペーン | c-test-2020-12-20 | ポストバックで識別しやすい値を設定します。 |

5. 生成したリンクを、後で使用できるようにコピーします。

**アトリビューションリンクの例：**

```http
https://app.appsflyer.com/id1543229303?pid=pitestap_int&c=c-test-2020-12-20
```

</Accordion>

<div id="set-advanced-privacy" />

<Accordion title="高プライバシーモード（AP）の設定">

<Image align="center" alt="AdvancedPrivacyOff.png" src="https://files.readme.io/ef845ea74cbaa0d3214e61c6e2229fd4b9026d0e221b19fecb9e3486e9b795eb-360014980157.png" width="357px" />

**［Enable Advanced Privacy（高プライバシーモードを有効にする）］の設定を変更するには、次の手順を実行します。**

1. AppsFlyerで、<strong>［My Apps（マイアプリ）］</strong>に移動します。
2. アプリid1543229303を選択します。
3. サイドメニューで<strong>［Collaborate（連携）］</strong> > <strong>［Active Integrations（有効な連携）］</strong>を選択し、自社のアドネットワークを選んで<strong>［Integration（連携）］</strong>タブを開きます。
4. 各テストシナリオに合わせて、<strong>［Enable Advanced Privacy（高プライバシーモードを有効にする）］</strong>を設定します。
5. <strong>［Save Integration（連携設定を保存）］</strong>をクリックします。

</Accordion>

<div id="test-app-integrated-in-your-account" />

<Accordion title="テストアプリと自社アカウントの連携の確認">

**自社アカウントでテストアプリを利用できることを確認するには、次の手順を実行します。**

1. AppsFlyerで、<strong>［My Apps（マイアプリ）］</strong>に移動します。
2. ［Available Apps（利用可能なアプリ）］に、**Partner Integrations id1543229303**アプリが表示されていることを確認します。表示されていない場合は、担当のPartner Development Managerにお問い合わせください。

</Accordion>

<div id="troubleshooting" />

<Accordion title="トラブルシューティング">

| 症状 | 原因 / 対処方法 |
| --- | --- |
| インストール日時が現在の時刻と一致しない | インストール前にアプリが削除されていませんでした。<br /><br />アプリを削除し、手順をやり直してください。 |
| メディアソースが自社のアドネットワークになっていない | アトリビューションリンクの**pid**に、正しい値が設定されていることを確認してください。正しいアトリビューションリンクを使用していることを確認してください。 |
| af\_statusがOrganicになっている | デバイスのiOSバージョンが、事前準備に記載された条件を満たしていることを確認してください。<br /><br />アトリビューションリンクの形式、特に**pid**の値を確認してください。 |

</Accordion>

<div data-zendesk-anchors="ios-integration-testing=ios%E9%80%A3%E6%90%BA%E3%83%86%E3%82%B9%E3%83%88 h_01HJR5YDW9ENA1B1AC1DQVX8SF=ios%E9%80%A3%E6%90%BA%E3%83%86%E3%82%B9%E3%83%88 testing-scope=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E7%AF%84%E5%9B%B2 h_01HJR5YDW92MXP9DDBX9C1928V=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E7%AF%84%E5%9B%B2 test-scenario-combinations=%E3%83%86%E3%82%B9%E3%83%88%E3%82%B7%E3%83%8A%E3%83%AA%E3%82%AA%E3%81%A8%E8%A8%AD%E5%AE%9A%E3%81%AE%E7%B5%84%E3%81%BF%E5%90%88%E3%82%8F%E3%81%9B h_01HJR5YDW9Q7B10MXB1V4AKH2D=%E3%83%86%E3%82%B9%E3%83%88%E3%82%B7%E3%83%8A%E3%83%AA%E3%82%AA%E3%81%A8%E8%A8%AD%E5%AE%9A%E3%81%AE%E7%B5%84%E3%81%BF%E5%90%88%E3%82%8F%E3%81%9B testing=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E5%AE%9F%E6%96%BD h_01HJR5YDW9AGY148E1ZD97JFRB=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E5%AE%9F%E6%96%BD h_01HJR5YDW9SGN9KH63CPZ54RM5=prerequisites test%E2%80%94advanced-privacy-off=test-advanced-privacy-off h_01HJR5YDWA20EQT5RE1EJ7QK2X=test-advanced-privacy-off advanced-privacy-off%E2%80%94test-results=%E9%AB%98%E3%83%97%E3%83%A9%E3%82%A4%E3%83%90%E3%82%B7%E3%83%BC%E3%83%A2%E3%83%BC%E3%83%89ap%E3%81%8C%E3%82%AA%E3%83%95%E3%81%AE%E5%A0%B4%E5%90%88%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88%E7%B5%90%E6%9E%9C h_01HJR5YDWAEAR22NPXF8ZD5QX6=%E9%AB%98%E3%83%97%E3%83%A9%E3%82%A4%E3%83%90%E3%82%B7%E3%83%BC%E3%83%A2%E3%83%BC%E3%83%89ap%E3%81%8C%E3%82%AA%E3%83%95%E3%81%AE%E5%A0%B4%E5%90%88%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88%E7%B5%90%E6%9E%9C test%E2%80%94advanced-privacy-on=test-advanced-privacy-on h_01HJR5YDWAY6B55BFQ1B0WJEHR=test-advanced-privacy-on advanced-privacy-on%E2%80%94test-results=%E9%AB%98%E3%83%97%E3%83%A9%E3%82%A4%E3%83%90%E3%82%B7%E3%83%BC%E3%83%A2%E3%83%BC%E3%83%89ap%E3%81%8C%E3%82%AA%E3%83%B3%E3%81%AE%E5%A0%B4%E5%90%88%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88%E7%B5%90%E6%9E%9C h_01HJR5YDWAK3DZ1Q0W3TSR7ZKZ=%E9%AB%98%E3%83%97%E3%83%A9%E3%82%A4%E3%83%90%E3%82%B7%E3%83%BC%E3%83%A2%E3%83%BC%E3%83%89ap%E3%81%8C%E3%82%AA%E3%83%B3%E3%81%AE%E5%A0%B4%E5%90%88%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88%E7%B5%90%E6%9E%9C supplementary-information-and-procedures=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1%E3%81%A8%E6%89%8B%E9%A0%86 h_01HJR5YDWA74Q46F6XKY5J375C=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1%E3%81%A8%E6%89%8B%E9%A0%86 h_01HJR5YDWASJWC1NGNABWR1VW5=about-the-partner-integrations-test-app h_01HJR5YDWA0WXWN5B5VNPK40FY=attribution-link h_01HJR5YDWA73BQB478D6N0R8GP=set-advanced-privacy h_01HJR5YDWAGZ5XMQJG1KX3J6CP=test-app-integrated-in-your-account h_01HJR5YDWAXRD7DVHTZPJCFM56=troubleshooting" />
