---
title: アドネットワーク向けコスト共有方式の比較
metadata:
  keywords:
    - clicks
    - Partner
    - cost
    - Ad Networks
    - Partners
    - ad spend
    - ROI360
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-maytav-avnat
    - ROI360
    - Ad Networks
  created_at: '2020-09-07T13:50:24Z'
  edited_at: '2026-11-12T12:03:46Z'
  id: 360012893658
  locale: ja
  section: Cost sharing for ad networks
  section_id: 6551141756177
  url: https://support.appsflyer.com/hc/ja/articles/360012893658
---
> **概要：** AppsFlyerのアドネットワークパートナーが利用できる、コスト共有の方法を比較します。

<div id="sharing-cost-with-appsflyer-and-advertisers" />

## AppsFlyerおよび広告主とのコスト共有

広告主はAppsFlyerを信頼できるデータソースとして利用し、ROIの評価や請求、マーケティング予算の配分を行っています。自社のアドネットワークを評価してもらうには、AppsFlyerへのコストデータの共有が欠かせません。 コストデータのないアドネットワークは、AppsFlyer管理画面の一覧で下位に表示されます。

アドネットワークは、以下のいずれかの方法でAppsFlyerにコストを共有します。 

* **InCost API**：AppsFlyerにデータを送信
* **Cost API**：AppsFlyerがデータを取得
* **コストインポート**：AppsFlyerにコストデータのファイルをアップロード・送信
* **クリック時のコスト送信：** アトリビューションリンクがクリックされるたびに、アドネットワークがコストを送信

<div id="cost-badge-for-ad-networks" />

### アドネットワーク向けの「Cost」バッジ

<Image align="center" alt="CostBadge.jpg" src="https://files.readme.io/6b660b68b932802f7982a3beb3a155ecc350de1b4cb3baede6e84ef0d704388c-360011247338.jpg" />

* <Anchor target="_blank" href="/marketers/ja/docs/partner-integrations#partner-details-and-performance">パートナーの詳細ページ</Anchor>には「Cost」バッジが表示され、InCost APIまたはCost APIを利用しているパートナーを確認できます。
* このバッジは、パートナーがコストデータの共有に対応していることを示します。
* 社内の分析と広範なユーザー調査から、広告主は常に新しいパートナーを探していることが分かっています。広告主はROI分析に基づいてマーケティングの成果を把握したいため、「Cost」バッジのあるパートナーは注目されやすくなります。

<div id="reporting-cost-options-available-to-ad-networks" />

### アドネットワークが利用できるコスト送信方式

| 方式 | 「Cost」バッジの対象 | 方式の特徴 |
| --- | --- | --- |
| <Anchor target="_blank" href="/partners/ja/docs/incost-api-for-ad-networks">InCost API</Anchor> | ✓ | InCostでのコスト送信をいつ開始するかは、アドネットワーク側で決められます。<br /><br />InCostには、以下の特徴があります。<ul><li>すべてのコストモデルに対応</li><li>正確で信頼性が高い</li><li>完全自動化</li><li>アドネットワーク側で以下を管理できます。<ul><li>データのアップロード方法</li><li>アップロードのタイミング（データの更新頻度）</li></ul></li><li>広告主がAppsFlyer管理画面で、コストデータのアップロード権限をパートナーに付与します。</li></ul>**制限事項**：<br /><br />AppsFlyerの代理店アカウントには対応していません。 |
| Cost API | ✓ | <ul><li>すべてのコストモデルに対応</li><li>正確</li><li>AppsFlyer上のコストデータを、パートナー側である程度管理できます。</li><li>AppsFlyerの代理店アカウントのコストに対応しています。</li><li>広告主がAppsFlyer管理画面でパートナーの認証情報を設定します。</li><li>データの更新頻度：4時間ごと、1日6回</li></ul>**制限事項**：<br /><br />連携の実施は、AppsFlyer側の優先順位によって決まります。 |
| <Anchor target="_blank" href="/partners/ja/docs/cost-import-for-ad-networks">コストインポート</Anchor><br /><br />（ファイルのアップロード） | いいえ | <ul><li>アドネットワーク側では、以下の対応を行います。<ul><li>自動化に必要な開発リソースがない場合は、データを手動でアップロード</li><li>データをアップロードするタイミングを管理</li><li>AppsFlyer上のコストデータを、ある程度管理</li><li>連携はアプリごとに行います。広告主がAppsFlyer管理画面で、コストデータのアップロード権限をパートナーに付与します。</li><li>アトリビューションデータとの照合には、キャンペーンIDではなくキャンペーン名を使用します。</li></ul></li></ul>**制限事項**：<ul><li>AppsFlyerの代理店アカウントには対応していません。</li><li>メール送信でアップロードを自動化した場合、失敗する可能性があります。</li></ul> |
| <Anchor target="_blank" href="/partners/ja/docs/cost-reporting-on-the-attribution-link-for-ad-networks">クリック時のコスト送信</Anchor><br /><br />（アトリビューションリンク経由） | いいえ | <ul><li>CPIキャンペーンで手軽に導入できます。</li><li>ほぼリアルタイム</li><li>広告主がSKAdNetworkを使用している場合、クリック時のコスト送信では精度が低くなることがあります。</li></ul>**制限事項**：<ul><li>コストモデルはCPIのみ対応</li><li>リンクで誤ったデータを送信した場合、後から修正できません。</li><li>リターゲティングには対応していません。</li><li>クリック時に送信されたコストは、データがある場合、SKAdNetworkダッシュボードに表示されます。</li></ul> |

<div data-zendesk-anchors="sharing-cost-with-appsflyer-and-advertisers=appsflyer%E3%81%8A%E3%82%88%E3%81%B3%E5%BA%83%E5%91%8A%E4%B8%BB%E3%81%A8%E3%81%AE%E3%82%B3%E3%82%B9%E3%83%88%E5%85%B1%E6%9C%89 h_01HN0A1ER3MNZM508ZCG9KP26P=appsflyer%E3%81%8A%E3%82%88%E3%81%B3%E5%BA%83%E5%91%8A%E4%B8%BB%E3%81%A8%E3%81%AE%E3%82%B3%E3%82%B9%E3%83%88%E5%85%B1%E6%9C%89 cost-badge-for-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%81%AEcost%E3%83%90%E3%83%83%E3%82%B8 h_01HN0A1ER4K1V4479W5SXCEC30=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%81%AEcost%E3%83%90%E3%83%83%E3%82%B8 reporting-cost-options-available-to-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%8C%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%B3%E3%82%B9%E3%83%88%E9%80%81%E4%BF%A1%E6%96%B9%E5%BC%8F h_01HN0A1ER4Y128ZHJERXS6A8ET=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%8C%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%B3%E3%82%B9%E3%83%88%E9%80%81%E4%BF%A1%E6%96%B9%E5%BC%8F" />
