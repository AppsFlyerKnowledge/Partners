---
title: ROI360のコスト送信方式 ｜ 代理店向け
metadata:
  keywords:
    - clicks
    - cost
    - Agencies
    - Partners
    - ad spend
    - Xpend
    - ROI360
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-maytav-avnat
    - Agencies
    - ROI360
  created_at: '2020-10-04T15:07:34Z'
  edited_at: '2026-11-12T12:03:52Z'
  id: 360014054998
  locale: ja
  section: Cost sharing for ad networks
  section_id: 6551141756177
  url: https://support.appsflyer.com/hc/ja/articles/360014054998
---
> **概要：** Cost APIと、クリック時のコスト送信によるコストデータの共有方法を説明します。Cost APIの利用には、プレミアムソリューションであるROI360の契約が必要です。

<div id="cost-reporting-for-agencies" />

## 代理店からのコスト送信

広告主はAppsFlyerを信頼できるデータソースとして利用し、ROIの評価や請求、マーケティング予算の配分を行っています。そのためには、すべてのコスト情報を1つのプラットフォームに集約する必要があります。 AppsFlyerのプレミアムソリューションであるROI360を使うと、広告主と代理店はAPI経由でコストデータを取得し、AppsFlyerの管理画面やレポートツールで確認できます。 

コストデータは、以下のいずれかの方法で集計できます。

* **Cost API**：AppsFlyerがパートナーからデータを取得
* **クリック時のコスト送信：** アトリビューションリンクがクリックされるたびに、アドネットワークがコストを送信

以下の表に、ROI360の契約の有無に応じて利用できるコスト集計機能を示します。

| 方式 | ROI360の契約が必要 | 説明 |
| --- | --- | --- |
| <Anchor target="_blank" href="/marketers/ja/docs/roi360-cost-aggregation-overview#ad-networks-supporting-cost-api">Cost API</Anchor> | はい | <ul><li>代理店は、アドネットワークのAPI認証情報を使って接続し、AppsFlyer管理画面でCost APIを有効にします。</li><li>コストデータは、<Anchor target="_blank" href="/marketers/ja/docs/view-agency-data">運用媒体の開示設定</Anchor>に応じて反映されます。 （SRNの場合は、クリックとインプレッションも含まれます。）</li><li>すべてのコストモデルに対応</li><li>正確</li><li>データの更新頻度：4時間ごと、1日6回。</li></ul> |
| <Anchor target="_blank" href="/partners/ja/docs/cost-reporting-on-the-attribution-link-for-ad-networks">クリック時のコスト送信</Anchor><br /><br />（アトリビューションリンク経由） | いいえ | <ul><li>代理店は、CPI、金額、コストの通貨をアトリビューションリンクで送信します。 AppsFlyerがコストを集計します。</li><li>データの鮮度：ほぼリアルタイム</li></ul>**制限事項：**<ul><li>コストモデルはCPIのみ対応</li><li>リンクで誤ったデータを送信した場合、後から修正できません。</li><li>クリック時に送信されたコストは、SKAdNetworkダッシュボードでは確認できません。</li><li>広告主がSKAdNetworkを使用している場合、クリック時のコスト送信では精度が低くなります。</li></ul> |

<div data-zendesk-anchors="cost-reporting-for-agencies=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%8B%E3%82%89%E3%81%AE%E3%82%B3%E3%82%B9%E3%83%88%E9%80%81%E4%BF%A1" />
