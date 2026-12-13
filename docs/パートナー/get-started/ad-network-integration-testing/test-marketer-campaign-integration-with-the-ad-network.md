---
title: 広告主のキャンペーンとアドネットワークの連携テスト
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
  created_at: '2021-12-08T04:41:04Z'
  edited_at: '2026-11-12T12:06:49Z'
  id: 4413093220113
  locale: ja
  section: Ad network integration testing
  section_id: 6551070667537
  url: https://support.appsflyer.com/hc/ja/articles/4413093220113
---
> **概要**：広告主のアプリを使い、アドネットワークとの連携をテストします。

<div id="prerequisites" />

## 事前準備

広告主と自社のアドネットワークの連携をテストする前に、以下の準備が必要です。

* テストデバイスの許可リストへの登録：テストに使用するすべてのデバイスを<Anchor target="_blank" href="/marketers/ja/docs/registering-test-devices">許可リストに登録</Anchor>するよう、広告主に依頼してください。
* アプリにAppsFlyer SDKが実装されている必要があります。
* アプリがGoogle PlayまたはiOSのApp Storeで公開されていない場合は、広告主にアプリの提供を依頼してください。
* 公開済みかどうかにかかわらず、アプリは<Anchor target="_blank" href="/marketers/ja/docs/adding-an-app-to-appsflyer">広告主のAppsFlyerアカウントに登録</Anchor>されている必要があります。

<div id="getting-started" />

## テストの開始

AppsFlyer管理画面を開きます。 <strong>［App search（アプリ検索）］</strong>画面で、広告主のアプリIDを入力します。

<div id="example" />

> 📄 **例**
>
> Android：**com.example.app**
>
> iOS：**id1234123412**

入力欄に緑色のチェックマークが表示されたら、青い矢印をクリックします。アプリの管理画面が開きます。

<Image align="center" alt="partner-app-search.png" src="https://files.readme.io/9fb3454de2eb7ea1cc7015151d75a9ae0835a60134b244227bf4da7f614a2a37-21414453165457.png" />

<div id="testing-live-apps" />

## 公開済みアプリのテスト

AppsFlyerで対象アプリの管理画面を開き、サイドメニューから<strong>［Active integrations（有効な連携）］</strong>を選択します。自社のアドネットワークを選択し、<strong>［Attribution link（アトリビューションリンク）］</strong>をクリックします。

<div id="important" />

> 🚧 **重要！**
>
> <strong>［Attribution link（アトリビューションリンク）］</strong>の設定項目がグレー表示で操作できない場合は、広告主に<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#permissions-tab">アドネットワークへの権限付与</Anchor>を依頼してください。必要な権限は、<strong>［Allow to configure integration（連携設定の変更を許可）］</strong>と<strong>［Allow to configure in-app events postbacks（アプリ内イベントポストバックの設定変更を許可）］</strong>です。
>
> または、広告主にアトリビューションリンクの提供を依頼することもできます。

<div id="installing-the-app-through-the-attribution-link" />

<Accordion title="アトリビューションリンク経由でのアプリのインストール">

これで、インストールのアトリビューションをテストするためのアトリビューションリンクを生成できます。

必要な情報や記録したいデータに応じて、アトリビューションリンクにパラメータを追加します。

<Image align="center" alt="partner-configure-attribution-link.png" src="https://files.readme.io/9402ab5b3d1750ffd3ae8a2867c751545bdfd5b79202e09c8c90b9bc0bbbef95-21414453180817.png" />

<div id="tip" />

> 👍 **ヒント**
>
> アトリビューションリンクに追加できるパラメータについては、<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">AppsFlyerのアトリビューションリンクの構造とパラメータ</Anchor>を参照してください。

</Accordion>

<div id="testing-install-attribution" />

<Accordion title="インストールのアトリビューションのテスト">

アトリビューションリンクをテストデバイスに送信します。ブラウザーでリンクを開き、アプリをインストールして起動します。

アトリビューションを行うには、アプリの起動が不可欠です。アプリを起動しないと、アトリビューションは記録されません。

その後、[管理画面でインストールを確認](/docs/test-marketer-campaign-integration-with-the-ad-network#管理画面でのインストールの確認)できます。

</Accordion>

<div id="testing-apps-in-development" />

## 開発中のアプリのテスト

アプリが未公開でも、広告主のキャンペーンと自社のアドネットワークの連携をテストできます。ただし、テストデバイスにインストールできるよう、広告主にアプリのファイル（.apkまたは.ipaファイル）の提供を依頼する必要があります。

<div id="generate-an-attribution-link" />

<Accordion title="アトリビューションリンクの生成">

アトリビューションリンクを生成します。[前述の手順](/docs/test-marketer-campaign-integration-with-the-ad-network#installing-the-app-through-the-attribution-link)に沿って生成できます。アトリビューションリンクをテストデバイスに送信し、デバイスのブラウザーで開きます。

以下の画面が表示されます。

<Image align="center" alt="app-not-available.png" src="https://files.readme.io/fda6290e4f0f995dbf04966c0a36b24fb246c4665ec367907178ed1d04edcf0c-21414453195921.png" />

これは想定どおりの結果です。アプリが未公開のため、アトリビューションリンクからアプリストアには移動しません。ただし、アトリビューションリンクは、アトリビューションを行ううえでは有効です。アトリビューションリンクとそのパラメータはAppsFlyerのサーバーに記録され、アトリビューションに使用されます。

</Accordion>

<div id="installing-the-app" />

<Accordion title="アプリのインストール">

広告主から提供されたファイルで、テストデバイスにアプリをインストールし、起動します。複数のインストールを発生させるには、アプリを削除して同じ手順を繰り返します。その後、[管理画面でインストールを確認](/docs/test-marketer-campaign-integration-with-the-ad-network#管理画面でのインストールの確認)できます。

</Accordion>

<div id="testing-in-app-events" />

## アプリ内イベントのテスト

<div id="note" />

> 📘 **注意**
>
> 公開済みのアプリでも開発中のアプリでも、アプリ内イベントのポストバックをテストできます。

アプリ内イベントのポストバックをテストする前に、広告主に連絡し、記録しているアプリ内イベントの種類と、アプリからそれらのイベントを発生させる方法を確認してください。

<div id="mapping-events" />

<Accordion title="イベントのマッピング">

広告主が自社のアドネットワークとの連携設定で、<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#g-in-app-event-postback-configuration">**［Configure in-app event postbacks（アプリ内イベントポストバックの設定変更）］**</Anchor>の権限を付与している場合、AppsFlyerのイベントを、自社サーバーで記録するイベントにマッピングできます。

AppsFlyerで対象アプリの管理画面を開き、サイドメニューから<strong>［Active integrations（有効な連携）］</strong>を選択し、自社のアドネットワークを選びます。 <strong>［Integration（連携）］</strong>タブで、<strong>［In-app event settings（アプリ内イベントの設定）］</strong>までスクロールします。アプリ内イベントを選択し、対応するイベントにマッピングします。

<Image align="center" alt="partner-in-app-events-postbacks-mapping.png" src="https://files.readme.io/2fe64793de5946d457a8fcb567db761c539755bdbe4cf910953b178eca84d841-21414453211793.png" />

</Accordion>

<div id="triggering-inapp-events" />

<Accordion title="アプリ内イベントの発生">

広告主が記録するアプリ内イベントを把握し、マッピングを設定したら、インストールしたアプリでいくつかのイベントを発生させます。

<div id="note-1" />

> 📘 **注意**
>
> アドネットワークはイベントダッシュボードを利用できません。オーバービューダッシュボードでアプリ内イベントを確認するには、広告主が<strong>［Access aggregate in-app events data（集計されたアプリ内イベントデータへのアクセス）］</strong>の<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#permissions-tab">アドネットワーク権限</Anchor>を付与する必要があります。ただし、[［In-app events postback（アプリ内イベントポストバック）］](/docs/test-marketer-campaign-integration-with-the-ad-network#ポストバックデータの検証)レポートから、アプリ内イベントに関するデータをエクスポートできます。

アプリ内イベントポストバックレポートでは、ポストバックURLやマッピングされたパラメータなどのデータを確認できます。レポートのデータを、自社サーバーで受信したポストバックのデータと比較し、ポストバックのデータが正確で、自社サーバーに正しく記録されていることを確認してください。

アプリ内イベントポストバックレポートをエクスポートしたら、以下を確認します。

1. <strong>［Media source（メディアソース）］</strong>欄で、イベントが自社のアドネットワークにアトリビューションされていること。
2. <strong>［Event name（イベント名）］</strong>欄のイベント名が正しいこと。
3. ポストバックが有効になっている場合、<strong>［Postback URL（ポストバックURL）］</strong>欄にイベント名と値が含まれていること。
4. <strong>［Postback URL（ポストバックURL）］</strong>欄で、アプリ内イベントが正しくマッピングされていること。

</Accordion>

<div id="viewing-installs-in-the-dashboard" />

## 管理画面でのインストールの確認

アプリをインストールして起動すると、管理画面で結果を確認できます。

<div id="important-1" />

> 🚧 **重要！**
>
> 複数のインストールを発生させるには、[デバイスを許可リストに登録しておく必要があります](/docs/test-marketer-campaign-integration-with-the-ad-network#事前準備)。

AppsFlyer管理画面を開き、サイドメニューから<strong>［Analyze（分析）］</strong> > <strong>［Overview（オーバービュー）］</strong>を選択します。

自社のアドネットワークで絞り込みます。自社のアドネットワークにアトリビューションされたクリック数とインストール数を確認できます。

クリックとインストールのデータは、<strong>［Overview（オーバービュー）］</strong>画面の上部に表示されます。 <strong>［Overview（オーバービュー）］</strong>画面には、<strong>［Breakdown by campaign（キャンペーン別の内訳）］</strong>と<strong>［Aggregated performance report（集計パフォーマンスレポート）］</strong>も表示されます。これらのセクションに表示されるキャンペーンが、アトリビューションリンクのキャンペーンパラメータと一致していることを確認してください。

<div id="verifying-postback-data" />

## ポストバックデータの検証

自社のアドネットワークにアトリビューションされたインストールが発生するたびに、インストールポストバックが送信されます。アプリ内イベントポストバックが有効になっている場合、インストールが自社のアドネットワークにアトリビューションされたアプリでイベントが発生すると、そのポストバックも送信されます。

<Anchor target="_blank" href="/marketers/ja/docs/raw-data-export-page">ローデータのエクスポート画面</Anchor>を開き、以下の2種類のポストバックレポートを生成します。

1. **インストール**
2. **アプリ内イベント**

どちらのレポートにも、<strong>［Postback URL（ポストバックURL）］</strong>列があります。この列には、レポートの種類に応じて、インストールまたはアプリ内イベントのポストバックURLが表示されます。

この列のデータを参照し、以下を確認します。

* 送信先のURLが正しいこと。
* URLに付加されたパラメータが、AppsFlyerのアトリビューションリンクに付加したパラメータに対応していること。
* アプリ内イベントのポストバックでは、イベントが正しくマッピングされていること。例：  
  `sdk_event=af_purchase&mapped-event=purchase`  
  `sdk_event=af_login&mapped-event=login`
* <strong>［Postback Error Message（ポストバックのエラーメッセージ）］</strong>列が空欄であること。

<div data-zendesk-anchors="prerequisites=%E4%BA%8B%E5%89%8D%E6%BA%96%E5%82%99 h_01HKA1DE8VKXM92D7S5BANFZJ4=%E4%BA%8B%E5%89%8D%E6%BA%96%E5%82%99 getting-started=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E9%96%8B%E5%A7%8B h_01HKA1DE8V9A9AJWYQR9VJQ0H8=%E3%83%86%E3%82%B9%E3%83%88%E3%81%AE%E9%96%8B%E5%A7%8B h_01HKA1DE8VA7HAM8BT3KZ8HYGP=%E4%BE%8B testing-live-apps=%E5%85%AC%E9%96%8B%E6%B8%88%E3%81%BF%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88 h_01HKA1DE8V0J2Y8DQ60J9S5DAK=%E5%85%AC%E9%96%8B%E6%B8%88%E3%81%BF%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88 h_01HKA1DE8VDQGKYSYFDF5K2HSX=%E9%87%8D%E8%A6%81 h_01HKA1DE8VEEH8YE1QT28QVFZQ=installing-the-app-through-the-attribution-link h_01HKA1DE8VV0K8J2AG7W0FDDWY=%E3%83%92%E3%83%B3%E3%83%88 h_01HKA1DE8VEH7S0JAJTJ91KE7X=testing-install-attribution testing-apps-in-development=%E9%96%8B%E7%99%BA%E4%B8%AD%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88 h_01HKA1DE8VK9RQGQ8BCG157H1Y=%E9%96%8B%E7%99%BA%E4%B8%AD%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88 h_01HKA1DE8VSPE0FFM65AFQRJ8S=generate-an-attribution-link h_01HKA1DE8V68Z5CM4EF7YBPHPS=installing-the-app testing-inapp-events=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88 h_01HKA1DE8VVJXK11BM77D3YWA5=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%81%AE%E3%83%86%E3%82%B9%E3%83%88 h_01HKA1DE8W2VT648E022BHJP0K=%E6%B3%A8%E6%84%8F h_01HKA1DE8WQVGPSTG2SQCM2BQW=mapping-events h_01HKA1DE8WRZPCX3GGV01ZK10K=triggering-inapp-events h_01HKA1DE8W8XXM4BK7843TAEJQ=%E6%B3%A8%E6%84%8F-1 viewing-installs-in-the-dashboard=%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%A7%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%AE%E7%A2%BA%E8%AA%8D h_01HKA1DE8WY7VCST4XDN1HWGC7=%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%A7%E3%81%AE%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%AE%E7%A2%BA%E8%AA%8D h_01HKA1DE8WYRTTNC2Q0VGKMM82=%E9%87%8D%E8%A6%81-1 verifying-postback-data=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E6%A4%9C%E8%A8%BC h_01HKA1DE8WEQY58XAPS9MBNGKE=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E6%A4%9C%E8%A8%BC" />
