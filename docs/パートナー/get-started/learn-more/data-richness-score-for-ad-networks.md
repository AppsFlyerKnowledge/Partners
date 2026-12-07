---
title: アドネットワークのデータ充実度スコア
metadata:
  keywords:
    - Ad Networks
    - Partners
    - attribution link
    - data richness score
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Mobile Attribution
    - Ad Networks
  created_at: '2020-06-03T09:27:03Z'
  edited_at: '2026-11-12T12:07:42Z'
  id: 360009443338
  locale: ja
  section: Learn more
  section_id: 6551121200017
  url: https://support.appsflyer.com/hc/ja/articles/360009443338
---
> **概要：** AppsFlyerのデータ充実度スコアを活用し、広告主に提供するデータの品質を向上させましょう。

広告主がキャンペーンを運用するアドネットワークから受け取るデータの品質は、マーケティングの意思決定に大きく影響することがあります。

アドネットワークが提供するデータは、その範囲、正確さ、細かさがネットワークによって異なります。データが不足していたり不正確だったりすると、広告主はAppsFlyerでキャンペーンの成果を十分に分析・最適化できなくなります。

AppsFlyerが提供する指標「データ充実度スコア」は、アドネットワークが提供するデータの網羅性を示します。このスコアはすべての広告主に公開されています。広告主は、各ネットワークの対応状況とデータ品質を把握し、十分な情報に基づいてビジネス上の判断を行えます。

スコアを最大限に高めるには、不足しているデータを補う必要があります。

<div id="data-richness-score" />

## データ充実度スコア

**データ充実度スコアを確認する手順：**

1. アカウントにログインします。
2. 管理しているいずれかのアプリのダッシュボードを開きます。
3. 左側のサイドバーで［**連携済みパートナー**］をクリックします。  
   自社のネットワーク名の下に、スコアのインジケーターが表示されます。

   <Image align="center" alt="integrated-partners-data-richness.png" src="https://files.readme.io/ee68f4ba63ef4e27292ed6b857e2cd05e4d83f8ba65a80655d1bf8b63df94f5f-360009360018.png" />

広告主は、AppsFlyerと連携している各アドネットワークのデータ充実度スコア（低・中・高）を確認できます。

<div id="included-data" />

### 評価対象のデータ

評価対象となる各データカテゴリのスコアを確認するには、インジケーターにカーソルを合わせます。ポップアップが開き、最終スコアと、キャンペーンデータ、広告データ、パブリッシャーデータの各グループが表示されます。

高いスコアを得るには、アドネットワークがすべてのクリックとインプレッションで、以下のパラメータを提供する必要があります。

* キャンペーンデータ：
  * キャンペーンID
  * キャンペーン名
* 広告データ：  
  * 広告セットID
  * 広告セット名
  * 広告ID
  * 広告名
  * 広告タイプ
* パブリッシャーデータ
  * サイトID
  * サブサイトID
  * チャネル

<div id="data-threshold" />

### スコア算出に必要なデータ量

* スコアは週次で算出され、上記のパラメータがどの程度そろっているかによって上下します。
* スコアを算出するには、コンバージョン（インストール、リアトリビューション、リエンゲージメント）が一定数以上必要です。ある週のコンバージョン数が最低件数に満たなかった場合、翌週はスコアのインジケーターが無効になり、データカテゴリも表示されません。

<div id="next-steps" />

## 次のステップ

パラメータを追加して、AppsFlyerでの連携内容や情報の表示を改善するには、以下を行います。

1. 現在の連携で不足しているパラメータを確認します。
   * <Anchor target="_blank" href="/partners/ja/docs/getting-started-onboarding-guide-for-ad-networks#パート1--連携設定とテスト">アトリビューションリンクのテンプレートについて確認する</Anchor>
   * <Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#計測リンクのパラメータ">使用できるパラメータの一覧を確認する</Anchor>
2. リンクテンプレートの更新や詳細については、担当のPDMにお問い合わせください。

<div data-zendesk-anchors="data-richness-score=%E3%83%87%E3%83%BC%E3%82%BF%E5%85%85%E5%AE%9F%E5%BA%A6%E3%82%B9%E3%82%B3%E3%82%A2 included-data=%E8%A9%95%E4%BE%A1%E5%AF%BE%E8%B1%A1%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF data-threshold=%E3%82%B9%E3%82%B3%E3%82%A2%E7%AE%97%E5%87%BA%E3%81%AB%E5%BF%85%E8%A6%81%E3%81%AA%E3%83%87%E3%83%BC%E3%82%BF%E9%87%8F next-steps=%E6%AC%A1%E3%81%AE%E3%82%B9%E3%83%86%E3%83%83%E3%83%97" />
