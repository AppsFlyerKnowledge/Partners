---
title: アドネットワーク向けAndroid連携テスト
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
  created_at: '2021-12-06T10:35:58Z'
  edited_at: '2026-11-12T12:06:44Z'
  id: 4412945443857
  locale: ja
  section: Ad network integration testing
  section_id: 6551070667537
  url: https://support.appsflyer.com/hc/ja/articles/4412945443857
---
> **概要：** AppsFlyer Partner Integrationsアプリでポストバックを発生させ、AppsFlyerとのAndroid連携をテストします。

<div id="android-integration-testing" />

## Android連携テスト

テストでは、以下を行います。

* Android版のAppsFlyer Partner Integrationsアプリを使い、テスト用にアプリをインストールし、購入のアプリ内イベントを発生させます。これにより、指定したエンドポイントにポストバックが送信されます。ログインと登録のアプリ内イベントもテストできます。
* ポストバックを受信したら、自社システムに取り込み、処理できることを確認します。

**テストの範囲**

以下の表に、設定の組み合わせに応じたテストシナリオを示します。

各シナリオで、インストールとアプリ内イベントをテストできます。アプリ内イベントについては、<Anchor target="_blank" href="/partners/ja/docs/test-marketer-campaign-integration-with-the-ad-network#mapping-events">アプリ内イベントのマッピング</Anchor>を使い、広告主のイベントを自社のイベントに対応付けることができます。

<div id="testing" />

## テストの実施

事前準備を済ませてから、以下の各セクションの手順に沿ってテストを実施してください。各テストのセクションには、結果の記録に使用できる表があります。

<div id="prerequisites" />

<Accordion title="事前準備">

テストを始める前に、以下の準備を済ませてください。

| 事前準備 |
| --- |
| <Anchor target="_blank" href="/partners/ja/docs/turn-on-test-app-integration-for-ad-networks">Androidテストアプリと自社アカウントの連携を設定します。</Anchor> |
| テストアプリが自社アカウントに連携されていることを確認します。 |
| <Anchor target="_blank" href="/partners/ja/docs/test-marketer-campaign-integration-with-the-ad-network#mapping-events">アプリ内イベントを自社のイベント名にマッピング</Anchor>します。マッピングするイベント名：`purchase`、`login`、`registration` |
| <Anchor target="_blank" href="/partners/ja/docs/ios-integration-testing-for-ad-networks#attribution-link">アトリビューションリンクを準備します。</Anchor> |
| Androidデバイスでインストールのアトリビューションをテストします。 |
| Androidデバイスでアプリ内イベントのアトリビューションをテストします。 |
| Androidデバイスでリターゲティングのアトリビューションをテストします。 |

</Accordion>

<div id="test-install-attribution" />

<Accordion title="インストールのアトリビューションのテスト">

**ポストバックを発生させるには、次の手順を実行します。**

1. 事前に準備したアトリビューションリンクをテストデバイスに送信します。
2. リンクをクリックし、アプリをインストールして起動します。  
   <strong>［Install Data（インストールデータ）］</strong>画面が表示されます。
3. 以下のパラメータで、アトリビューションが正しく行われたことを確認します。正しくアトリビューションされていない場合は、[トラブルシューティング](/docs/android-integration-testing-for-ad-networks#troubleshooting)を参照してください。

   1. `install_time`：現在の時刻に近い値になっていること。時刻はUTCです。
   2. `af_status: Non-organic`：この値になっていない場合、インストールはアトリビューションされていません。
   3. `media_source`：自社のアドネットワークになっていること。
4. <strong>［In-App Event Tests（アプリ内イベントのテスト）］</strong>をタップします。
5. <strong>［Purchase Event（購入イベント）］</strong>をタップします。  
   購入イベントの確認メッセージが表示されます。
6. 以下を確認します。
   1. インストールと購入のポストバックを受信していること。
   2. イベント名が正しくマッピングされていること（アプリ内イベントをマッピングした場合）。
   3. ポストバックを自社システムに取り込み、処理できること。

</Accordion>

<div id="supplementary-information-and-procedures" />

## 補足情報と手順

<div id="about-the-partner-integrations-test-app" />

<Accordion title="Partner Integrationsテストアプリについて">

Partner Integrationsアプリは、Google Playで入手できます。このアプリは、インストールとアプリ内イベントをAppsFlyerに送信します。

アプリを初めて起動すると、<strong>［Install Data（インストールデータ）］</strong>画面に、AppsFlyerに記録されたコンバージョンデータが表示されます。アプリの画面を操作して、テスト用のアプリ内イベントを発生させます。

以下の機能を利用できます。

* **［In-App Event Tests（アプリ内イベントのテスト）］**  
  `purchase`、`login`、`registration`のアプリ内イベントを送信します。テストアプリのイベント名を自社のイベント名にマッピングすると、ポストバックに自社のイベント名が設定されます。

</Accordion>

<div id="attribution-link" />

<Accordion title="アトリビューションリンク">

以下のいずれかの方法で、AppsFlyer管理画面からアトリビューションリンクを準備します。

* AppsFlyer管理画面でリンクを生成します。
* 以下のサンプルリンクを編集します。

**管理画面でリンクを生成するには、次の手順を実行します。**

1. AppsFlyerの上部メニューから、<strong>［My Apps（マイアプリ）］</strong>を選択します。
2. **adNetworkTest**を選択します。
3. AppsFlyerのサイドメニューで<strong>［Collaborate（連携）］</strong> > <strong>［Active Integrations（有効な連携）］</strong>を選択し、自社のアドネットワークを選んで<strong>［Attribution link（アトリビューションリンク）］</strong>タブを開きます。
4. ［Attribution link（アトリビューションリンク）］タブで、表に記載されたパラメータを設定します。必要に応じて、ほかのパラメータも追加できます。アトリビューションリンクへのリンク 

| パラメータ | 設定値の例 | 補足 |
| --- | --- | --- |
| <span id="campaign"></span>キャンペーン | c-test-2020-12-20 | ポストバックで識別しやすい値を設定します。 |
| <span id="pid"></span>PID | pitestap |  |

5. 生成したリンクを、後で使用できるようにコピーします。

**アトリビューションリンクの例：**

```http
https://app.appsflyer.com/com.appsflyer.adNetworkTest?pid=pitestap_int&c=c-test-2020-12-20
```

</Accordion>

<div id="test-app-integrated-in-your-account" />

<Accordion title="テストアプリと自社アカウントの連携の確認">

**自社アカウントでテストアプリを利用できることを確認するには、次の手順を実行します。**

1. AppsFlyerの上部メニューから、<strong>［My Apps（マイアプリ）］</strong>に移動します。
2. ［Available Apps（利用可能なアプリ）］に、**Partner Integrations adNetworkTest**アプリが表示されていることを確認します。表示されていない場合は、担当のPartner Development Managerにお問い合わせください。

</Accordion>

<div id="troubleshooting" />

<Accordion title="トラブルシューティング">

| 症状 | 原因 / 対処方法 |
| --- | --- |
| インストール日時が現在の時刻と一致しない | インストール前にアプリが削除されていませんでした。<br /><br />アプリを削除し、手順をやり直してください。 |
| メディアソースが自社のアドネットワークになっていない | アトリビューションリンクの**pid**に、正しい値が設定されていることを確認してください。正しいアトリビューションリンクを使用していることを確認してください。 |
| af\_statusがOrganicになっている | アトリビューションリンクの形式、特に**pid**の値を確認してください。 |

</Accordion>

<div id="test-retargeting-attribution" />

<Accordion title="リターゲティングのアトリビューションのテスト">

リターゲティングのアトリビューションもテストできます。手順はほぼ同じですが、アトリビューションリンクにパラメータを1つ追加します。

新しいアトリビューションリンクを生成し、`is_retargeting=true`パラメータを追加します。

```http
https://app.appsflyer.com/com.appsflyer.adNetworkTest?pid=YOUR_PID&c=YOUR_CAMPAIGN&af_click_lookback=7d
          &clickid={clickid}&is_retargeting=true
```

リターゲティングリンクを使ってアプリをインストールします。手順は、[インストールのアトリビューションのテスト](/docs/android-integration-testing-for-ad-networks#test-install-attribution)と同じです。

<div id="viewing-retargeted-installs-in-the-dashboard" />

### 管理画面でのリターゲティング経由のインストールの確認

AppsFlyer管理画面を開き、左側のメニューで<strong>［Re-targeting（リターゲティング）］</strong>をクリックします。リターゲティング経由のインストールが管理画面に表示されるまで、最大30分かかります。

<Image align="center" alt="com_appsflyer_adNetworkTest-retargeting.png" src="https://files.readme.io/e46789b004be2f4fc15f095ba11a0f3f5d03abb1240e54e4b534285e3e4efd8d-21266228899601.png" />

</Accordion>

<div id="test-viewthrough-attribution" />

<Accordion title="ビュースルーアトリビューションのテスト">

1. AppsFlyerで、<strong>［My Apps（マイアプリ）］</strong>に移動します。
2. **adNetworkTest**を選択します。
3. AppsFlyerのサイドメニューで<strong>［Collaborate（連携）］</strong> > <strong>［Active Integrations（有効な連携）］</strong>を選択し、自社のアドネットワークを選んで<strong>［Integration（連携）］</strong>タブを開きます。
4. <strong>［Enable view-through attribution（ビュースルーアトリビューションを有効にする）］</strong>がオンになっていることを確認します。
5. インプレッション用のアトリビューションリンクをコピーします。

   ```http
   https://impression.appsflyer.com/com.appsflyer.adNetworkTest?pid=YOUR_PID&c=YOUR_CAMPAIGN&af_viewthrough_lookback=24h&advertising_id=YOUR_GAID&af_siteid=YOUR_SITEID
   ```

   パラメータを以下の値に置き換えます。

   * {"YOUR_PID"}：AppsFlyerから提供されたパートナーID（末尾が*{"_int"}*のID）
   * YOUR\_CAMPAIGN：任意のキャンペーン名
   * YOUR\_GAID：Google広告ID
   * YOUR\_SITEID：任意のサイトID

   注意：ここでは、テストに必要な基本的なパラメータをリンクに指定しています。必要に応じて、ビュースルーアトリビューションリンクにほかのパラメータを追加できます。
6. ビュースルーアトリビューションリンクをテストデバイスに送信します。
7. ブラウザーでリンクを開き、ストアからアプリをインストールします。
8. アプリを起動します。  
   以下の画面が表示されます。

   <Image align="center" alt="vta-testing-postback.png" src="https://files.readme.io/88b6720928d7540eeb2fe8f42f39ecdccc04655aa49f95d08dba5741d5e39982-4831106525457.png" />

   このメッセージが表示されない場合は、ビュースルーアトリビューションリンクの形式が正しいことを確認してください。アプリをアンインストールし、新しいテストデバイスでビュースルーアトリビューションリンクを使って再インストールします。

ヒント

より詳しく結果を確認するには、新しいテストデバイスでビュースルーアトリビューションリンクを使い、インストール手順を繰り返してください。アプリをアンインストールし、リンク内のパラメータ（キャンペーン名、af\_siteid、advertising\_id）を変更してから、URLをクリックして再度インストールします。

<div id="view-installs-in-the-dashboard" />

### 管理画面でのインストールの確認

アプリをインストールして起動すると、AppsFlyer管理画面で結果を確認できます。

インストールがアプリの管理画面に表示されるまで、最大30分かかります。

</Accordion>

<div id="raw-data-export" />

<Accordion title="ローデータのエクスポート">

インストールが自社のアドネットワークにアトリビューションされたアプリに関するデータを、CSV形式でエクスポートできます。

エクスポートできるデータは、以下のとおりです。

* インストール
* アプリ内イベント
* リターゲティング経由のインストール
* リターゲティングキャンペーン経由でインストールされたアプリのアプリ内イベント

**ローデータをエクスポートするには**、次の手順を実行します。

1. AppsFlyerで、**［Report（レポート）］** > <strong>［Raw data export（ローデータのエクスポート）］</strong>に移動します。
2. 日付範囲を選択します。
3. レポートを選択します。  
   数分以内にレポートがダウンロードされます。

</Accordion>

<div id="verify-postback-data" />

<Accordion title="ポストバックデータの検証">

インストールが発生するたびに、ポストバックが自社のサーバーに送信されます。ポストバックURL、その構造、付加されるパラメータを確認するには、<strong>［Installation postbacks（インストールポストバック）］</strong>レポートをエクスポートします。

<strong>［Installation postbacks（インストールポストバック）］</strong>レポートには、<strong>［Postback URL（ポストバックURL）］</strong>列があります。この列には、インストールごとに生成されたポストバックURLが表示されます。

この列のデータを参照し、以下を確認します。

* 送信先のURLが正しいこと。
* URLに付加されたパラメータが、AppsFlyerのアトリビューションリンクに付加したパラメータに対応していること。
* <strong>［Postback Error Message（ポストバックのエラーメッセージ）］</strong>列が空欄であること。

</Accordion>

<div data-zendesk-anchors="android-integration-testing=android%E9%80%A3%E6%90%BA%E3%83%86%E3%82%B9%E3%83%88 h_01HJR6V0MYJXD4QSRT95SVXTWH=android%E9%80%A3%E6%90%BA%E3%83%86%E3%82%B9%E3%83%88 testing=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E5%AE%9F%E6%96%BD h_01HJR6V0MYBPC3CSAJTTQSWGAR=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E5%AE%9F%E6%96%BD h_01HJR6V0MYG42PPWXT7H2AGTAE=prerequisites h_01HJR6V0MYDRZGQQ74TJWDJ2WS=test-install-attribution supplementary-information-and-procedures=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1%E3%81%A8%E6%89%8B%E9%A0%86 h_01HJR6V0MYZ5NG21FEKB4HY6HT=%E8%A3%9C%E8%B6%B3%E6%83%85%E5%A0%B1%E3%81%A8%E6%89%8B%E9%A0%86 h_01HJR6V0MYTZCS097RQP9HG7GY=about-the-partner-integrations-test-app h_01HJR6V0MYVCNVHNCPZ29KRA4K=attribution-link h_01HJR6V0MY6JZXP2NX9YJ9ZY2T=test-app-integrated-in-your-account h_01HJR6V0MYWK7WAAFHRYPCVM7N=troubleshooting h_01HJR6V0MY2SSP17ZEWRM3NXKE=test-retargeting-attribution viewing-retargeted-installs-in-the-dashboard=%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%A7%E3%81%AE%E3%83%AA%E3%82%BF%E3%83%BC%E3%82%B2%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E7%B5%8C%E7%94%B1%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%AE%E7%A2%BA%E8%AA%8D h_01HJR6V0MYPC0AZF05YF32Z571=%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%A7%E3%81%AE%E3%83%AA%E3%82%BF%E3%83%BC%E3%82%B2%E3%83%86%E3%82%A3%E3%83%B3%E3%82%B0%E7%B5%8C%E7%94%B1%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%AE%E7%A2%BA%E8%AA%8D h_01HJR6V0MY027J9PKXZZ4TCXRX=test-viewthrough-attribution view-installs-in-the-dashboard=%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%A7%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%AE%E7%A2%BA%E8%AA%8D h_01HJR6V0MZ4VA3V8CA3PN5Z31K=%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%A7%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%AE%E7%A2%BA%E8%AA%8D h_01HJR6V0MZCZ3E8NCR6DG6P6P1=raw-data-export h_01HJR6V0MZAHSXCTEZKTVWM96V=verify-postback-data" />
