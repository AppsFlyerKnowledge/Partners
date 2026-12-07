---
title: APIパートナー向けData Lockerレポート
metadata:
  keywords:
    - Advertisers
    - Partners
    - marketing partners
    - Marketers
    - Data Locker
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-rona-einat
    - Marketers
    - Data Locker
  created_at: '2023-01-08T11:32:00Z'
  edited_at: '2026-11-12T12:01:54Z'
  id: 12000718524561
  locale: ja
  section: Data Locker
  section_id: 6551591547409
  url: https://support.appsflyer.com/hc/ja/articles/12000718524561
---
> **概要**：本記事に記載するレポートは、APIパートナーのData Lockerで利用できます。データの共有を受けるには、広告主（アプリ所有者）から、本記事で説明するデータアクセス権限を付与してもらう必要があります。

<div id="data-locker-reports-for-api-partners" />

## APIパートナー向けData Lockerレポート

APIパートナーがレポートを取得するには、以下の対応が必要です。

* 広告主から、<Anchor target="_blank" href="/partners/ja/docs/access-to-aggregated-analytics-tools-for-api-partners#grant-permission-to-a-partner">集計分析レポートへのアクセス権限</Anchor>が付与されていることを確認します。
* <Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners#set-up-data-locker">Data Lockerを設定</Anchor>します。**注意**：ステップ3～4は省略してください。

APIパートナーは、以下の日次レポートを利用できます。

* <Anchor target="_blank" href="/marketers/ja/docs/cohort-analytics-via-data-locker">コホート ｜ 統合</Anchor>（日次）
* <Anchor target="_blank" href="/marketers/ja/docs/cohort-analytics-via-data-locker">コホート ｜ ユーザー獲得</Anchor>（日次）
* <Anchor target="_blank" href="/marketers/ja/docs/cohort-analytics-via-data-locker">コホート ｜ リターゲティング</Anchor>（日次）
* より早く最新データを確認できる<Anchor target="_blank" href="/marketers/ja/docs/advanced-aggregated-reports-in-data-locker">詳細集計レポート（バージョン管理対応）</Anchor>も利用できます。

レポートはh=23フォルダに配信されます。

<div id="specifications-and-limitations" />

<Accordion title="仕様と制限事項">

| 項目 | 説明 |
| --- | --- |
| 運用媒体の開示設定 | 非対応 |
| アプリごとのタイムゾーン | 詳細集計レポート（バージョン管理対応）で利用可能 |
| アプリごとの通貨 | 対応 |
| オーガニックデータ | 利用可能 |
| 非オーガニックデータ | 利用可能 |
| コストデータ | 利用不可 |
| データが利用可能になる時刻 | <ul><li>日次コホートレポートの場合：<ul><li>通常、翌日の10:00（UTC）までに、前日分のh=23フォルダで利用可能になります。たとえば、月曜日に発生したデータのレポートは、月曜日のh=23フォルダに保存されます。</li><li>例外として、広告収益イベントのデータは、発生日（Day 0）から3日後に反映されます。つまり、月曜日のレポートに含まれる広告収益イベントは、土曜日に発生したものです。</li></ul></li><li>バージョン管理に対応したレポートの初回版は、通常06:00（UTC）までに利用可能になります。</li></ul> |

項目

</Accordion>

<div id="see-also" />

> 📄 **関連情報**
>
> * <Anchor target="_blank" href="/partners/ja/docs/access-to-aggregated-analytics-tools-for-api-partners">APIパートナー向けの集計分析ツール</Anchor>

<div data-zendesk-anchors="data-locker-reports-for-marketing-partners=api%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%90%91%E3%81%91data-locker%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HBZZ5BFJC82MW9JQ9MEX991S=api%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E5%90%91%E3%81%91data-locker%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HBZZ5BFJYFH54X70RJ63CJCV=specifications-and-limitations h_01HE7RFGCZ65YJRX1VCND691CX=%E9%96%A2%E9%80%A3%E6%83%85%E5%A0%B1" />
