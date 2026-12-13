---
title: APIパートナー向けの集計分析ツールへのアクセス
metadata:
  keywords:
    - Advertisers
    - Ad Networks
    - Partners
    - Premium API
    - Marketers
    - Marketing Analytics
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-nohar-avigal
    - Marketers
    - Marketing Analytics
    - Ad Networks
  created_at: '2020-02-17T10:50:10Z'
  edited_at: '2026-11-12T12:01:36Z'
  id: 360005854857
  locale: ja
  section: Aggregate data
  section_id: 6551715006353
  url: https://support.appsflyer.com/hc/ja/articles/360005854857
---
> **At a glance:** APIパートナーは、広告主から権限を付与されると、APIトークンを使って広告主のデータにアクセスし、プラットフォームからパフォーマンス指標を取得できます。

<div id="api-token-permissions" />

## APIトークンの権限

<Image align="center" alt="api-access-permissions.jpg" src="https://files.readme.io/7961394cb39cf1e6f85d77cd732183edea5fb1408c220ca05b23ae7bbb50138e-23701010316689.jpg" width="439px" />

広告主は、アプリ単位で次の権限を付与できます：

| 権限の種類 | レポートツール | 制限事項 |
| --- | --- | --- |
| 集計分析レポート | <Anchor target="_blank" href="/marketers/ja/docs/cohort-analytics-via-data-locker">Data Lockerによるコホート分析データ</Anchor> | X Adsのキャンペーンデータは、同社の制限により、APIパートナーには提供されません。 |
| SKANレポート | <ul><li><Anchor target="_blank" href="/marketers/ja/docs/skan-aggregated-performance-report-api">SKANパフォーマンスレポート</Anchor></li><li><Anchor target="_blank" href="/marketers/ja/docs/skan-aggregated-postback-arrival-date-api">SKAN集計ポストバックレポート</Anchor></li></ul> | -- |


<div id="considerations" />

### 留意事項

* **広告主側**
  * 広告主は、前述の表に記載した権限をAPIパートナーに付与できます。
* **パートナー側**
  * APIでデータを取得できます。**注意**：セキュリティは、AppsFlyerのダッシュボードで確認できる認証用の<Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">トークン</Anchor>によって確保されます。このトークンは、すべてのアプリと広告主で共通して使えます。
  * Data Lockerからデータを取得できます。
  * 広告主は、自社のアプリデータへのアクセス権限を取り消すことができます。取り消しても、パートナーの認証情報には影響しません。

<Accordion title="パートナーにアクセス権限を付与する">

> 🚧 **Important**
>
> **警告**
>
> * この種類の権限を付与すると、パートナーは、他のパートナーが獲得したトラフィックやオーガニックのデータも含め、データにアクセスできるようになります。
> * トークンはパートナーと共有しないでください。

**パートナーにAPIアクセスを許可するには：**

1. AppsFlyerのサイドメニューで、**連携** > **連携済みパートナー**を選択します。
2. パートナーを検索して選択します。
3. **連携を設定**をクリックします。連携の設定ページが表示されます。
4. **APIアクセス**タブで、1つ以上の権限をオンにします。次の権限から選択できます：
   * **集計分析レポート**
   * **SKAdNetworkレポート**（iOSアプリ向け。Data Lockerには関係しません）
5. **APIアクセスを保存**をクリックします。
6. 必要なAPIアクセスを有効にしたことを、パートナーに連絡します。

</Accordion>

<div data-zendesk-anchors="api-access-permissions=api%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%81%AE%E6%A8%A9%E9%99%90 h_01HGG3N6KVF9MCQRW8594YG0HV=api%E3%83%88%E3%83%BC%E3%82%AF%E3%83%B3%E3%81%AE%E6%A8%A9%E9%99%90 considerations=%E7%95%99%E6%84%8F%E4%BA%8B%E9%A0%85 h_01HT2J7ZFVDA812R35948XXEM1=%E7%95%99%E6%84%8F%E4%BA%8B%E9%A0%85 h_01KZXND2TWVKK51RH3JWNMFENK=%E7%95%99%E6%84%8F%E4%BA%8B%E9%A0%85" />
