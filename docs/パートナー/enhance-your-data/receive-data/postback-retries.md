---
title: ポストバックの再送
metadata:
  keywords:
    - Advertisers
    - Ad Networks
    - Partners
    - Marketers
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Marketers
    - Mobile Attribution
    - Ad Networks
  created_at: '2018-08-06T04:59:54Z'
  edited_at: '2026-11-12T12:04:24Z'
  id: 360001376085
  locale: ja
  section: Receive data
  section_id: 6551235995281
  url: https://support.appsflyer.com/hc/ja/articles/360001376085
---
> **概要：** AppsFlyerによるポストバックの再送の仕組みと、連携パートナー側で必要な設定について説明します。

<div id="introduction" />

## はじめに

パートナーへのポストバックは、AppsFlyerとパートナーの連携を支える重要な仕組みです。どのようなシステムでも一時的に応答できなくなることがあるため、AppsFlyerでは送信に失敗したポストバックを再送できます。

<div id="important-information" />

## 確認事項

<div id="when-does-appsflyer-retry-a-failed-postback" />

<Accordion title="ポストバックはどのような場合に再送されますか？">

受信側のサーバーでエラーが発生し、5XXのレスポンスが返された場合に再送されます。

</Accordion>

<div id="how-often-does-appsflyer-retry-a-failed-postback" />

<Accordion title="ポストバックは何回、どのくらいの間隔で再送されますか？">

初回の送信に失敗すると、15分間隔で最大4回再送されます。初回の送信を含め、同じポストバックが送信される回数は最大5回です。

</Accordion>

<div id="can-retried-postbacks-be-identified-in-postback-reports" />

<Accordion title="ポストバックレポートで再送されたポストバックを見分けられますか？">

ローデータのポストバックレポートにある「ポストバックの再送（Postback Retry）」列で確認できます。初回に送信されたポストバックでは、この列は空欄です。再送されたポストバックでは、この列にTRUEが入ります。

</Accordion>

<div id="how-can-a-partner-identify-the-total-eventual-failed-postbacks-in-the-postback-report" />

<Accordion title="最終的に送信に失敗したポストバックを、レポートで確認するにはどうすればよいですか？">

同じポストバックについて「ポストバックの再送（Postback Retry）」列がTRUEの行が4件あり、Postback HTTP Response Codeにもエラーコードが記録されている場合、そのポストバックは再送を含めてパートナーへの送信に失敗しています。

</Accordion>

<div id="is-there-anything-special-a-partner-should-consider-about-retried-postbacks" />

<Accordion title="再送されるポストバックについて、パートナー側で注意すべき点はありますか？">

パートナー側のシステムでポストバックを受信して正常に処理できていても、レスポンスの送信時にエラーや遅延が発生すると、送信失敗とみなされ、15分後に再送されます。そのため、パートナー側でデータが重複する可能性があります。パートナー側で重複を排除する仕組みを実装する必要があります。

</Accordion>

<div id="are-postback-retries-automatically-enabled-for-all-partners" />

<Accordion title="ポストバックの再送は、すべてのパートナーで自動的に有効になりますか？">

いいえ。利用を希望する場合は、担当のPDMに有効化を依頼してください。

</Accordion>

<div data-zendesk-anchors="introduction=%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB important-information=%E7%A2%BA%E8%AA%8D%E4%BA%8B%E9%A0%85" />
