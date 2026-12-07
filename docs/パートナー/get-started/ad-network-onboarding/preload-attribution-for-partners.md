---
title: パートナー向けプリロードアトリビューション
metadata:
  keywords:
    - Partners
    - Marketers
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-alina-koifman
    - Marketers
    - Mobile Attribution
  created_at: '2023-05-15T09:45:55Z'
  edited_at: '2026-11-12T12:07:10Z'
  id: 15321350340241
  locale: ja
  section: Ad network onboarding
  section_id: 6551058566033
  url: https://support.appsflyer.com/hc/ja/articles/15321350340241
---
> **概要：** デバイスメーカー（OEM）での製造時や、ユーザーがデバイスの電源を初めて入れた際にアプリをプリロードするキャンペーンに、モバイルアプリのインストールをアトリビューションします。

<div id="overview" />

## 概要

プリロードパートナーは、AppsFlyerのプリロードアトリビューションに対応することで、アプリのインストールをプリロードキャンペーンにアトリビューションできます。プリロードキャンペーンでは、プリロードパートナーが工場で、またはデバイスの初回起動時（電源を初めて入れたとき）に、デバイスにアプリをインストールします。

プリロードパートナーには、以下が含まれます。

* デバイスメーカー（OEM）
* アプリの発見を支援するプラットフォーム
* 携帯通信事業者

プリロードキャンペーンのアトリビューションには、以下の3つの方法があります。

* ［推奨］AppsFlyerリファラ
* Google Play自動インストール（PAI）
* ［旧方式］システムプロパティを使用した工場でのプリロード

コンバージョンが発生するたびに、自社にポストバックが送信されます。

<Anchor target="_blank" href="/marketers/ja/docs/appsflyer-attribution-model#preload-campaigns">プリロードキャンペーンのアトリビューション方法の詳細</Anchor>

<div id="set-up-preload-attribution" />

## プリロードアトリビューションの設定

プリロードアトリビューションを設定するには：

1. 自社が<Anchor target="_blank" href="/partners/ja/docs/getting-started-onboarding-guide-for-ad-networks">AppsFlyerの連携済みパートナー</Anchor>であることを確認します。
2. 広告主の要件に応じて、連携するプリロードアトリビューションの方式を選択します。**注意**：各連携には、AppsFlyerパートナーアカウントと個別のPIDが必要です。サポートウィジェットからPartner Solutionsチームにお問い合わせください。
   * ［推奨］<Anchor target="_blank" href="/marketers/ja/docs/set-up-appsflyer-preload-referrer-attribution">AppsFlyerリファラ</Anchor>：連携手順については、担当のPDMにお問い合わせください。
   * <Anchor target="_blank" href="/marketers/ja/docs/measure-preload-campaigns-with-google-play-install">Google Play自動インストール（PAI）</Anchor>：以下のUTMパラメータを使い、PAIキャンペーン用のGoogle Play Referrer APIにメディアソース情報を設定します。`utm_source=play-auto-installs&utm_medium=preload&utm_campaign=brandnamepai_int`。例：`utm_source=play-auto-installs&utm_medium=preload&utm_campaign=xiaomipai_int`。
3. サポートウィジェットからAppsFlyerのPartner Solutionsチームに連絡し、連携を完了します。必要に応じて、ポストバックも設定します。  
   **注意**：<Anchor target="_blank" href="/marketers/ja/docs/measure-preload-campaigns-with-google-play-install#プリロードパートナーへのポストバック">Google PAI</Anchor>と<Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-ad-networks">AppsFlyerリファラ / Androidマニフェストファイル</Anchor>によるプリロードで、対応しているポストバックマクロを確認してください。

<div data-zendesk-anchors="organic-search-attribution=%E6%A6%82%E8%A6%81 h_01HQFFB20SKDVW1X3ECMZCZQW0=%E6%A6%82%E8%A6%81 set-up-preload-attribution=%E3%83%97%E3%83%AA%E3%83%AD%E3%83%BC%E3%83%89%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E8%A8%AD%E5%AE%9A h_01HQFFB20S6KJH3PBF5N2190TJ=%E3%83%97%E3%83%AA%E3%83%AD%E3%83%BC%E3%83%89%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%81%AE%E8%A8%AD%E5%AE%9A" />
