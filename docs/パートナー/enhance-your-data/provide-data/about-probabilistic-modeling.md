---
title: 確率論的モデリングについて
metadata:
  keywords:
    - Marketers
    - Data Management
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-yael-sharabi
    - Marketers
    - Data Management
  created_at: '2025-10-21T14:32:11Z'
  edited_at: '2026-11-12T12:04:04Z'
  id: 40188089592209
  locale: ja
  section: Provide data
  section_id: 6551209900817
  url: https://support.appsflyer.com/hc/ja/articles/40188089592209
---
> **概要：** リファラや広告IDなどの確定的な情報が得られない場合に、AppsFlyerが確率論的モデリングを適用できるよう、広告エンゲージメントデータを設定する方法を説明します。

<div id="about-probabilistic-modeling" />

## 確率論的モデリングについて

AppsFlyerは、プライバシーに配慮した統計的な手法である確率論的モデリングを使用して、アプリ開発者のマーケティングキャンペーンの成果をレポートします。アプリ開発者には、キャンペーン単位で集計したパフォーマンスレポートが提供されます。

**手法の特徴**

* 統計を使用する手法で、一意のIDには基づきません。
* リファラや広告IDを利用できない場合の代替手法として使用されます。ルックバック期間内にリファラやIDマッチングによるクリックがある場合は、これらの決定論的アトリビューション手法が優先されます。

<div id="when-is-probabilistic-modeling-used" />

### 確率論的モデリングが適用されるケース

顧客が別途設定している場合を除き、確定的なデータを利用できない以下のようなケースでは、確率論的モデリングが適用されます。

* Webからアプリへのコンバージョン
* デバイスをまたぐユーザー体験（例：PCで広告を見た後、モバイル端末にアプリをインストールする場合）
* 決定論的アトリビューションを利用できないCTV、PC、ゲームコンソールの環境

<div data-zendesk-anchors="about-probabilistic-modeling-attribution=%E7%A2%BA%E7%8E%87%E8%AB%96%E7%9A%84%E3%83%A2%E3%83%87%E3%83%AA%E3%83%B3%E3%82%B0%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01K83JWQ84H0P1WABG939X55KD=%E7%A2%BA%E7%8E%87%E8%AB%96%E7%9A%84%E3%83%A2%E3%83%87%E3%83%AA%E3%83%B3%E3%82%B0%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 when-is-probabilistic-modeling-used=%E7%A2%BA%E7%8E%87%E8%AB%96%E7%9A%84%E3%83%A2%E3%83%87%E3%83%AA%E3%83%B3%E3%82%B0%E3%81%8C%E9%81%A9%E7%94%A8%E3%81%95%E3%82%8C%E3%82%8B%E3%82%B1%E3%83%BC%E3%82%B9 h_01K83JWQ8412VK2ZN39CQ5TJEZ=%E7%A2%BA%E7%8E%87%E8%AB%96%E7%9A%84%E3%83%A2%E3%83%87%E3%83%AA%E3%83%B3%E3%82%B0%E3%81%8C%E9%81%A9%E7%94%A8%E3%81%95%E3%82%8C%E3%82%8B%E3%82%B1%E3%83%BC%E3%82%B9" />
