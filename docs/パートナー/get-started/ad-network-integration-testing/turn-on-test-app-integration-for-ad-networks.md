---
title: アドネットワーク向けテストアプリの連携の有効化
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
  created_at: '2021-05-22T15:56:20Z'
  edited_at: '2026-11-12T12:06:52Z'
  id: 360020713538
  locale: ja
  section: Ad network integration testing
  section_id: 6551070667537
  url: https://support.appsflyer.com/hc/ja/articles/360020713538
---
> **At a glance:** 連携テストを行うアドネットワークは、アプリとの連携を有効にする必要があります。

<div id="option-2-use-an-advertisers-app" />

<div id="option-1-use-the-appsflyer-test-apps" />

<div id="test-your-integration-ios-and-android" />

## アドネットワーク向けテストアプリ（iOS / Android）

連携とポストバックの設定を済ませたら、AppsFlyerのテストアプリを使って連携をテストする必要があります。テストを始める前に、アプリとの連携を有効にし、必要に応じてアドネットワークの追加権限を付与します。連携の有効化は、アプリごとに1回行います。

| テストアプリの種類 | アプリ名またはID |
| --- | --- |
| <Anchor target="_blank" href="/partners/ja/docs/getting-started-onboarding-guide-for-ad-networks#パート2--広告主のアプリを使ったテスト">Android</Anchor> | com.appsflyer.adNetworkTest |
| <Anchor target="_blank" href="/partners/ja/docs/ios-integration-testing-for-ad-networks">iOS</Anchor> | id1543229303 |
| <Anchor target="_blank" href="/partners/ja/docs/skan-integration-guide-for-ad-networks">SKAdNetwork</Anchor> | <ul><li>id888707085</li><li>id888707086</li><li>id888707087</li></ul> |

### 連携の有効化の手順

以下の手順で、対象のテストアプリとの連携を有効にします。この手順は、アプリごとに1回実行します。

**テストアプリとの連携を有効にし、権限を付与するには**、次の手順を実行します。

1. AppsFlyerで、上の表に記載されたテストアプリを選択します。
2. AppsFlyerのサイドメニューから、**［Collaborate（連携）］** > **［Partner Integrations（パートナー連携）］** > <strong>［Active Integrations（有効な連携）］</strong>を選択します。
3. 自社のアドネットワークを選択します。
4. **アプリとの連携を有効にするには**、次の手順を実行します。  
   1. <strong>［Integration（連携）］</strong>タブを開きます。
   2. <strong>［Activate Partner（パートナーを有効にする）］</strong>をオンにします。
   3. <strong>［Save integration（連携設定を保存）］</strong>をクリックします。
5. **権限を付与するには**、次の手順を実行します。
   1. <strong>［Permissions（権限）］</strong>タブを開きます。
   2. <strong>［Configure integration（連携設定の変更）］</strong>をオンにします。
   3. **［Configure in-app event postbacks（アプリ内イベントポストバックの設定変更）］をオンにします。**
   4. <strong>［Save permissions（権限を保存）］</strong>をクリックします。

<div data-zendesk-anchors="test-apps-for-ad-networks-ios-and-android=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%83%86%E3%82%B9%E3%83%88%E3%82%A2%E3%83%97%E3%83%AAios--android h_01HKA15VM7FM69X0AZ1V2H5XPJ=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%83%86%E3%82%B9%E3%83%88%E3%82%A2%E3%83%97%E3%83%AAios--android activation-procedure=%E9%80%A3%E6%90%BA%E3%81%AE%E6%9C%89%E5%8A%B9%E5%8C%96%E3%81%AE%E6%89%8B%E9%A0%86 h_01HKA15VM7J47374WMRG5132GN=%E9%80%A3%E6%90%BA%E3%81%AE%E6%9C%89%E5%8A%B9%E5%8C%96%E3%81%AE%E6%89%8B%E9%A0%86" />
