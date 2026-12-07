---
title: アドネットワーク向けコストインポート
metadata:
  keywords:
    - Ad Networks
    - Partners
    - Gray
    - ROI360
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-maytav-avnat
    - ROI360
    - Ad Networks
  created_at: '2019-10-20T06:03:13Z'
  edited_at: '2026-11-12T12:03:41Z'
  id: 360002868097
  locale: ja
  section: Cost sharing for ad networks
  section_id: 6551141756177
  url: https://support.appsflyer.com/hc/ja/articles/360002868097
---
> **概要：** アドネットワークがCSVファイルを使って、広告主のキャンペーンコストをAppsFlyerに直接送信する方法を説明します。

<div id="cost-import-for-ad-networks" />

## アドネットワーク向けコストインポート

<Image align="center" alt="AdspendIngestion.jpg" src="https://files.readme.io/e870005c5f20531a2d06cc78b47a82a8a1f730f2c04728f5d0a5674c1c70129a-24507313816337.jpg" />

<div id="overview" />

#### 概要

* 以下の広告費情報を含むCSVファイルを作成します。
  * 広告費の発生日
  * アプリID（同じ所有者のアプリであれば、1つのファイルに複数のアプリを含められます）
  * メディアソース（1ファイルにつき1つ）
  * キャンペーン名
  * 広告費の金額
  * ［任意］地域
  * ［任意］通貨（デフォルトはUSD）
* AppsFlyerのアドネットワークアカウントを使い、メールまたはアップロードでAppsFlyerにファイルを送信します。   
  **注意：**
  * 初めてファイルを送信する前に、広告主からアドネットワークにコストインポートの権限を付与してもらう必要があります。権限の付与はアプリごとに1回だけ必要で、短時間で完了します。
  * 一度アップロードしたファイルは、取り消せません。
* 取り込み状況を確認し、ファイルにエラーがないことを確かめてください。

<div id="submitting-ad-spend-files-for-ad-networks" />

### アドネットワークからの広告費ファイルの送信

* 広告費ファイルは、アップロードまたはメールで取り込めます。
* ［推奨］CSVの形式に問題があった場合に対処しやすいため、初めはアップロード方式を使用してください。
* 代理店のコストデータをインポートできるのは広告主のみです。アドネットワークからはインポートできません。

<div id="submission-by-file-upload" />

#### アップロードによる送信

**コストインポートのファイルをアップロードする手順：**

1. ［対象のアプリごとに1回必要］<Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-permissions-for-ad-networks">広告主にコストインポートの権限付与を依頼します</Anchor>。
2. <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#prepare-csv-file-with-cost-data">指定の形式とデータ構成に従ってCSVファイルを作成します</Anchor>。
3. <Anchor target="_blank" href="https://hq1.appsflyer.com/auth/login">AppsFlyerのアドネットワークアカウントにログインします</Anchor>。
4. <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#upload-file">ファイルをアップロードして取り込みます</Anchor>。
5. AppsFlyer管理画面で、以下の取り込み状況を確認します。

   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">ステータス</Anchor>
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#matched-rows">一致した行</Anchor>
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">コストインポートの操作</Anchor>
6. その他の操作：
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">以前の取り込みデータの上書き</Anchor>
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">インポートを取り消す</Anchor>

<div id="submission-by-email" />

#### メールによる送信

**コストインポートのファイルをメールで送信する手順：**

1. ［対象のアプリごとに1回必要］<Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-permissions-for-ad-networks">広告主にコストインポートの権限付与を依頼します</Anchor>。
2. <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#prepare-csv-file-with-cost-data">指定の形式とデータ構成に従ってCSVファイルを作成します</Anchor>。
3. コストインポートのトークンをまだ取得していない場合は、以下の手順で取得します。ファイルをメールで送信する際に必要です。
   * <Anchor target="_blank" href="https://hq1.appsflyer.com/auth/login">AppsFlyerのアドネットワークアカウントにログインします</Anchor>。
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#token-for-email-import">広告費トークン（Ad Spend token）を取得します</Anchor>。 注意：すべての広告主に同じトークンを使用します。
4. <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#email-file">メール</Anchor>でファイルを送信します。
5. AppsFlyerからステータスレポートがメールで届き、取り込みの成否や問題の有無を確認できます。**注意**：ステータスメールが届かない場合は、<Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">コストインポートの管理画面</Anchor>を確認してください。
6. AppsFlyer管理画面で、以下の取り込み状況を確認します。

   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">ステータス</Anchor>
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#matched-rows">一致した行</Anchor>
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">コストインポートの操作</Anchor>
7. その他の操作：
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">以前の取り込みデータの上書き</Anchor>
   * <Anchor target="_blank" href="/marketers/ja/docs/import-cost-data#cost-import-dashboard">インポートを取り消す</Anchor>

<div data-zendesk-anchors="ad-spend-ingestion-for-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%82%B3%E3%82%B9%E3%83%88%E3%82%A4%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%88 h_01HX94WSX07YEG40X66TMRFJGA=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91%E3%82%B3%E3%82%B9%E3%83%88%E3%82%A4%E3%83%B3%E3%83%9D%E3%83%BC%E3%83%88 overview=%E6%A6%82%E8%A6%81 h_01HX94WSX0HR2KTGRT7MQ481Y6=%E6%A6%82%E8%A6%81 submitting-ad-spend-files-for-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%8B%E3%82%89%E3%81%AE%E5%BA%83%E5%91%8A%E8%B2%BB%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E9%80%81%E4%BF%A1 h_01HX94WSX0G429FTHKYCG07BB9=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%8B%E3%82%89%E3%81%AE%E5%BA%83%E5%91%8A%E8%B2%BB%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E9%80%81%E4%BF%A1 submission-by-file-upload=%E3%82%A2%E3%83%83%E3%83%97%E3%83%AD%E3%83%BC%E3%83%89%E3%81%AB%E3%82%88%E3%82%8B%E9%80%81%E4%BF%A1 h_01HX94WSX0ENTJEDMXWRHDCP0D=%E3%82%A2%E3%83%83%E3%83%97%E3%83%AD%E3%83%BC%E3%83%89%E3%81%AB%E3%82%88%E3%82%8B%E9%80%81%E4%BF%A1 submission-by-email=%E3%83%A1%E3%83%BC%E3%83%AB%E3%81%AB%E3%82%88%E3%82%8B%E9%80%81%E4%BF%A1 h_01HX94WSX0HVTMFQQ0NMW0VSKP=%E3%83%A1%E3%83%BC%E3%83%AB%E3%81%AB%E3%82%88%E3%82%8B%E9%80%81%E4%BF%A1" />
