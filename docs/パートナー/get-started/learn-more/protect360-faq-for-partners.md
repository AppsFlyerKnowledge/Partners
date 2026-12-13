---
title: Protect360 ｜ パートナー向けFAQ
metadata:
  keywords:
    - Agencies
    - Ad Networks
    - Partners
    - Protect360
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-roy-yanai
    - Protect360
    - Agencies
    - Ad Networks
  created_at: '2023-06-12T12:43:34Z'
  edited_at: '2026-11-12T12:07:48Z'
  id: 16091549732497
  locale: ja
  section: Learn more
  section_id: 6551121200017
  url: https://support.appsflyer.com/hc/ja/articles/16091549732497
---
> **概要：** Protect360について、パートナーからよく寄せられる質問と回答を紹介します。

<div id="impression-level-anomalies" />

## インプレッション単位の異常

<div id="why-are-impressionsclicks-being-capped" />

<Accordion title="インプレッションに上限制御が適用されるのはなぜですか？">

AppsFlyerのProtect360は、広告エンゲージメントへの上限制御を判断する際に、インプレッション数、コンバージョン率（CVR）、検出された異常の割合、通常のアクティビティの変動、業種や地域ごとの基準値など、さまざまなパラメータを考慮します。アルゴリズムは動的に変化し、傾向の変化を反映するために1時間ごとに更新されます。

上限制御が発動すると、Protect360は、現在の24時間サイクル内で、対象アプリに対するそのアドネットワークのインプレッションをブロックします。つまり、上限に達した後に発生したインプレッションはAppsFlyerに記録されず、アトリビューションの対象にもなりません。

成果につながっていないにもかかわらず、異常に多くの広告エンゲージメントが発生しているキャンペーンやパブリッシャーの配信を停止することで、上限の超過を避けられます。

以下の記事もご覧ください。  
<Anchor target="_blank" href="/partners/ja/docs/protect360-for-integrated-partners#インプレッションの受け付け制限キャッピング">インプレッションの上限制御</Anchor>  
<Anchor target="_blank" href="/partners/ja/docs/protect360-for-integrated-partners#faq">上限制御に関するFAQ</Anchor>

</Accordion>

<div id="the-attribution-of-installs-is-being-blocked-due-to-click-flooding-click-spamming-but-i-see-a-good-conversion-rate" />

<Accordion title="コンバージョン率が高いのに、クリック洪水を理由にインストールがブロックされるのはなぜですか？">

クリック洪水の検出アルゴリズムは、1日のうちにさまざまな間隔で実行されます。内部のパラメータと判定ロジックに基づく上限を超えると、そのパブリッシャーの広告エンゲージメントはアトリビューションの対象外になります。

**注意：** クリック洪水の検出アルゴリズムの一部は、アプリを横断して機能します。そのため、同じ不正な配信元から発生した異常は、他の広告対象アプリでも認識されます。

関連情報：<Anchor target="_blank" href="https://www.appsflyer.com/glossary/click-flooding/">クリック洪水とは</Anchor>

</Accordion>

<div id="installin-app-event-level-anomalies" />

## インストール / アプリ内イベント単位の異常

<div id="why-was-my-test-install-rejected-from-attribution" />

<Accordion title="テストインストールのアトリビューションがブロックされたのはなぜですか？">

AppsFlyerの不正検出では、個々のインストールやインストールのグループ（クラスター）など、複数の保護レイヤーで異なる分析手法を適用します。グループは、パブリッシャー、メディアソース、アプリなど、さまざまな単位で集計して調査されます。 各グループを全体として捉える統計アルゴリズムや機械学習アルゴリズムを用いて、不正なアクティビティを調査します。そのため、あるグループが統計的に高い有意性をもって不正と判定されると、そのグループ内のすべてのインストールが不正とみなされます。大量の不正なアクティビティに正当なインストールを混ぜ、不正の兆候を十分に「薄める」ことでブロックを回避しようとする手口は、よく知られています。

デフォルトでは、受信したすべてのインストールが本番のトラフィックとして扱われます。テストインストールをProtect360のアルゴリズムによる評価の対象から除外するには、テストの前に<Anchor target="_blank" href="/marketers/ja/docs/registering-test-devices">こちらの記事</Anchor>の手順に従い、使用するデバイスをテストデバイスとして登録してください。

</Accordion>

<div id="What-detection-methods-are-used-to-detect-install-rejections" />

<Accordion title="インストールのブロックには、どの検出方法が使われていますか？">

理由を詳しく把握するには、そのブロックに紐づく「不正の詳細理由」を確認してください。このデータは、各広告主から付与されたアクセス権限に応じて、Protect360のレポートとダッシュボードでも確認できます。

関連情報：<Anchor target="_blank" href="/marketers/ja/docs/protect360-raw-data-reports#ブロック理由">Protect360のブロック理由</Anchor>

</Accordion>

<div id="protect360-data-visibility-and-comprehension" />

## Protect360のデータの閲覧と理解

<div id="how-do-i-gain-visibility-into-the-protect360-results" />

<Accordion title="Protect360の検出結果を確認するには、どうすればよいですか？">

各広告主からアクセス権限を付与されると、Protect360のダッシュボードとローデータレポートで不正の検出結果を確認できます。

以下の記事もご覧ください。  
<Anchor target="_blank" href="/marketers/ja/docs/protect360-dashboard">Protect360ダッシュボード</Anchor>  
<Anchor target="_blank" href="/marketers/ja/docs/protect360-raw-data-reports#ローデータレポートの取得">Protect360のローデータレポート</Anchor>

</Accordion>

<div id="how-can-i-get-notified-in-realtime-about-blocked-traffic" />

<Accordion title="ブロックされたトラフィックをリアルタイムで把握するには、どうすればよいですか？">

Protect360がインストールのアトリビューションをブロックするたびに、AppsFlyerはその結果を通知するポストバックをアドネットワークに提供します。

<Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">連携管理</Anchor>で、ポストバックテンプレートに「ブロックされたポストバック」用のパラメータを追加すると、このポストバックを有効にできます。

</Accordion>

<div id="why-do-i-see-spikes-in-postattribution-detections" />

<Accordion title="ポストアトリビューションでの検出が急増するのはなぜですか？">

アトリビューション前のリアルタイム検出とポストアトリビューションでの検出は、いずれもAppsFlyerのProtect360による異常検出の仕組みで、適用されるタイミングが異なります。

リアルタイム検出と比べ、ポストアトリビューションでの検出は、インストール後に収集されるデータをより多く利用します。その間に異常が確認された場合、Protect360は異常なアクティビティを記録し、ポストアトリビューションのカテゴリに表示します。

このため、一部の検出方法（timestamp\_anomalies、behavioral\_anomaliesなど）では、リアルタイムよりもポストアトリビューションで検出されやすくなります。個々のインストールのデータだけでは判断できなくても、その分布を統計的に分析すると、有意な傾向が明らかになるためです。

詳しくは、<Anchor target="_blank" href="/marketers/ja/docs/protect360-anti-fraud-guide#postattribution-detection">ポストアトリビューションでの検出</Anchor>をご覧ください。

</Accordion>

<div data-zendesk-anchors="click-impression-level-anomalies=%E3%82%A4%E3%83%B3%E3%83%97%E3%83%AC%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E5%8D%98%E4%BD%8D%E3%81%AE%E7%95%B0%E5%B8%B8 01H8GKS08Y22PX2SBTW5ME02C4=%E3%82%A4%E3%83%B3%E3%83%97%E3%83%AC%E3%83%83%E3%82%B7%E3%83%A7%E3%83%B3%E5%8D%98%E4%BD%8D%E3%81%AE%E7%95%B0%E5%B8%B8 01H8GKS08YXVK4CPNW9TX9XBYN=why-are-impressionsclicks-being-capped 01H8GKS08ZGNTMNZ5JH846T9Q9=the-attribution-of-installs-is-being-blocked-due-to-click-flooding-click-spamming-but-i-see-a-good-conversion-rate install-inapp-event-level-anomalies=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB--%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E5%8D%98%E4%BD%8D%E3%81%AE%E7%95%B0%E5%B8%B8 01H8GKS08ZRA7YT9FWJNBBSV4Q=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB--%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E5%8D%98%E4%BD%8D%E3%81%AE%E7%95%B0%E5%B8%B8 01H8GKS08Z2M0RTMR4GM1BJE7G=why-was-my-test-install-rejected-from-attribution What-detection-methods-are-used-to-detect-install-rejections%3F=What-detection-methods-are-used-to-detect-install-rejections 01H8H30KARRPAPT9XRREDYKHVT=What-detection-methods-are-used-to-detect-install-rejections protect360-data-visibility-and-understanding=protect360%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E9%96%B2%E8%A6%A7%E3%81%A8%E7%90%86%E8%A7%A3 01H8GKS08ZX2W1G0K165H96N4Z=protect360%E3%81%AE%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E9%96%B2%E8%A6%A7%E3%81%A8%E7%90%86%E8%A7%A3 01H8GKS08ZGEEK0HQVCRD546MW=how-do-i-gain-visibility-into-the-protect360-results 01H8GKS08ZC6SB4PT53JG5QKHG=how-can-i-get-notified-in-realtime-about-blocked-traffic 01H8GKS08Z673WG6C6JGW31F42=why-do-i-see-spikes-in-postattribution-detections" />
