---
title: Audiences ｜ アドネットワーク向け接続FAQ
metadata:
  keywords:
    - Advertisers
    - Ad Networks
    - Partners
    - Marketers
    - Audience Segmentation
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-neama-benhabib
    - Marketers
    - Audience Segmentation
    - Ad Networks
  created_at: '2023-11-27T08:25:39Z'
  edited_at: '2026-11-12T12:07:40Z'
  id: 20459388348305
  locale: ja
  section: Learn more
  section_id: 6551121200017
  url: https://support.appsflyer.com/hc/ja/articles/20459388348305
---
> **概要：** アドネットワークの皆さまへ。 Audiencesのパートナー接続について、よくある質問と回答を紹介します。

<div id="api-key-and-partner-pull-key" />

## APIキーとパートナープルキー

<div id="what-are-the-api-key-and-testing-api-key-used-for" />

<Accordion title="APIキーとテスト用APIキーは、何に使用しますか？">

**APIキー**は、パートナーが広告主ごとに発行する一意のキーです。各API呼び出しで広告主を識別するために使用します。通常は、長い16進数の文字列です（例：d41ac239b3b918e28fa0c）。テスト時には、**テスト用APIキー**をご提供いただく必要があります。AppsFlyerは、このキーを使用してオーディエンス連携をテストします。

</Accordion>

<div id="what-is-the-partner_pull_key" />

<Accordion title="PARTNER_PULL_KEY とは何ですか？">

`PARTNER_PULL_KEY`は、AppsFlyerが生成し、パートナーごとに発行するキーです。パートナーは、このキーをURL内のテンプレート変数`{{PARTNER_PULL_KEY}}`に指定して、セグメントファイルをダウンロードします。

</Accordion>

<div id="how-and-when-does-the-partner-get-the-partner_pull_key" />

<Accordion title="PARTNER_PULL_KEY? は、いつ、どのように受け取れますか？">

後の段階で`/sync`エンドポイントをテストする際に、AppsFlyerのAudiencesチームから`PARTNER_PULL_KEY`をお送りします。

</Accordion>

<div id="audience-file-size-and-limitations" />

## オーディエンスファイルのサイズと制限

<div id="is-there-a-limitation-on-segment-size" />

<Accordion title="セグメントのサイズに制限はありますか？">

データは、マルチパートアップロードでAWS S3にアップロードします。 AWSの制限については、以下をご覧ください：https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html

</Accordion>

<div id="how-large-are-the-files" />

<Accordion title="ファイルのサイズはどの程度ですか？">

大きなファイルにも対応しています。最終的には、AWS S3に保存されるCSVファイルになります。 AWSの制限については、以下をご覧ください：https://docs.aws.amazon.com/AmazonS3/latest/userguide/qfacts.html

</Accordion>

<div id="is-there-an-upper-limit-for-device-id-rows" />

<Accordion title="デバイスIDの行数に上限はありますか？">

行数の上限は、AWSのファイルサイズ上限である5Tによって決まります。

</Accordion>

<div id="can-we-use-a-direct-amazon-aws-pathbucket-for-the-audience-api" />

<Accordion title="オーディエンスAPIで、Amazon AWSのパスやバケットを直接使用できますか？">

はい。AppsFlyerがAWSバケットを用意し、ファイルの保存先となるAWS上のパスへの署名付きURLをお送りします。

</Accordion>

<div id="is-the-file-compressed" />

<Accordion title="ファイルは圧縮されていますか？">

いいえ。圧縮されていません。

</Accordion>

<div id="does-the-audience-have-a-default-validity-period" />

<Accordion title="オーディエンスには、デフォルトの有効期間がありますか？">

オーディエンスに有効期限はありません。作成して接続したオーディエンスは、毎日アップロードされます。ただし、オーディエンスを削除すると、それ以降はアップロードされなくなります。

</Accordion>

<div id="is-the-file-format-linebreak-separated-or-comma-separated-and-is-the-first-line-a-heading-like--advertiser_id" />

<Accordion title="ファイルは改行区切りですか、それともカンマ区切りですか？先頭行には、 advertiser_id のようなヘッダーが入りますか？">

改行区切りです。先頭行には、アップロードする識別子に応じて、`advertiser_id_sha256`などのヘッダーが入ります。

</Accordion>

<div id="will-each-sync-request-have-urls-to-all-3-files-adid-email-and-phone" />

<Accordion title="各 /sync リクエストには、3つすべてのファイル（たとえば、ADID、メールアドレス、電話番号）のURLが含まれますか？">

各`/sync`リクエストには、その連携で対応しているファイルのURLが含まれます。 ADID、メールアドレス、電話番号に対応している場合は、その3つのURLが含まれます。

</Accordion>

<div id="as-a-result-of-step-3-sync-we-get-a-link-to-download-an-audience-file-is-it-possible-to-generate-and-share-such-url-templates-without-an-api-synchronization" />

<Accordion title="手順3（ /sync ）の結果として、オーディエンスファイルをダウンロードするリンクを受け取ります。 APIで同期せずに、このようなURLテンプレートを生成して共有することはできますか？">

現時点ではできません。 URLは、パートナー固有の`PARTNER_PULL_KEY`に基づいて生成されます。テスト段階でURLをお渡しするので、その際にテストできます。

URLの例：

`https://audiencespull.appsflyer.com/{{PARTNER_PULL_KEY}}/12cjv4dq1zyxz3nh-HASHED.csv?X-Amz-A` lgorithm=AWS1-HMAC-SHA256&X-Amz-Date=20190503T091923Z&X-Amz-SignedHeaders=host&X-Amz-Expires=3599&X-Amz-Credential=AKIB22QYTATEGB2HBFJR%2F20190603%2Feu-west-1%2Fs3%2Faws4\_request&X-Amz-Signature=c8287819a21d2f7832154df609c55ab8c0afe53540d542918b2739a9234923a

</Accordion>

<div id="what-do-we-need-container_id-for" />

<Accordion title="container_id は、何に使用しますか？">

指定されたコンテナIDに対し、API経由でオーディエンスのデバイスIDを送信します。オーディエンス連携の開発には、オーディエンスのコンテナを作成する必要があります。

</Accordion>

<div id="api-calls-responses-and-status-codes" />

## APIの呼び出し、レスポンス、ステータスコード

<div id="when-should-the-partner-return-a-response" />

<Accordion title="どのタイミングでレスポンスを返す必要がありますか？">

`/validate`：APIキーが、パートナーに提供されたキーと一致したときに返します。

`/create`：パートナー側でコンテナを作成したときに返します。

`/sync`：AppsFlyerからの呼び出しを受信し、ファイルにアクセスできることを確認したら、レスポンスを返してください。ファイルのダウンロードと処理は、レスポンスを返した後で行えます。リンクからダウンロードできる期間は2時間です。

</Accordion>

<div id="how-should-partners-handle-failed-requests" />

<Accordion title="失敗したリクエストは、どのように処理すればよいですか？">

以下のステータスコードで処理します。

200：リクエストが成功した場合

401：APIキーが無効な場合（認証エラー）

その他のケースには、標準では対応していません。その他のケースでは、広告主に、一般的なエラーによるアップロード失敗として表示されます。問題が繰り返し発生する場合は、対応についてAppsFlyerにご相談ください。

</Accordion>

<div id="when-are-these-endpoints-being-called-by-appsflyer" />

<Accordion title="AppsFlyerは、どのタイミングでパートナーのエンドポイントを呼び出しますか？">

`/validate`：広告主がパートナーへの新しい接続を作成するたびに、1回呼び出します。

`/create`：コンテナごとに1回のみ呼び出します。新しいオーディエンスが初めてパートナーに接続されるたびに`/create`エンドポイントを呼び出し、コンテナIDを保存します。 `/create`を呼び出すたびに、異なるコンテナIDを返してください。 AppsFlyer側では、プラットフォームとオーディエンス名を分けて管理しています。つまり、プラットフォームごとに別のオーディエンスがあり、それぞれ`/create`を呼び出します。

`/sync`：アップロードを開始するたびに呼び出します。すべてのAppsFlyerオーディエンスを定期アップロードする日次処理のほか、広告主が管理画面またはAPI呼び出しで手動アップロードを開始したときにも呼び出します。

</Accordion>

<div id="are-sync-requests-made-only-once-or-will-appsflyer-rerun-the-requests-later" />

<Accordion title="/sync リクエストは1回だけですか？後から再実行されることもありますか？">

`/sync`リクエストは、アップロードを開始するたびに送信されます。すべてのAppsFlyerオーディエンスを定期アップロードする日次処理のほか、広告主が管理画面またはAPI呼び出しで手動アップロードを開始したときにも送信されます。

</Accordion>

<div id="how-often-does-appsflyer-send-out-calls-to-the-sync-endpoint" />

<Accordion title="AppsFlyerは、どのくらいの頻度で /sync エンドポイントを呼び出しますか？">

取引している広告主の数と、広告主がアップロードするオーディエンスの数によって異なります。オーディエンスを1件アップロードするたびに、`/sync`エンドポイントを呼び出します。すべてのAppsFlyerオーディエンスを定期アップロードする日次処理のほか、広告主が管理画面またはAPI呼び出しで手動アップロードを開始したときにも呼び出します。

</Accordion>

<div id="if-it-has-high-traffic-can-partners-have-a-different-api-than-the-other-two-ie-routes-or-even-domain" />

<Accordion title="トラフィックが多い場合、複数のAPIエンドポイント（複数のルートやドメインなど）を用意できますか？">

現在のAPIで、比較的多くのトラフィックを処理できるようにする方法を推奨します。 APIの変更も可能ですが、連携の完了が数週間から数か月遅れる場合があります。

</Accordion>

<div id="naming-rules" />

## 命名規則

<div id="in-the-validate-interface-is-the-api_key-field-a-string-or-string-array" />

<Accordion title="/validate インターフェースの api_key フィールドは、文字列ですか、それとも文字列の配列ですか？">

文字列です。

</Accordion>

<div id="in-the-create-interface-does-the-name-field-audience-name-only-need-to-support-pure-english-or-does-it-need-to-support-other-character-sets-what-are-the-validation-rules-for-names" />

<Accordion title="/create インターフェースの name フィールド（オーディエンス名）は、英字のみに対応すればよいですか？それとも、他の文字セットにも対応する必要がありますか？名前の入力ルールは何ですか？">

オーディエンス名は、AppsFlyerの管理画面に表示される名前と同じです。

* 2～100文字の一意の名前にする必要があります。
* すべての言語に対応しています。
* 特殊記号（$、%、^、@など）にも対応しています。

</Accordion>

<div id="in-the-create-interface-must-container_id-be-pure-numbers-or-can-it-support-english" />

<Accordion title="/create インターフェースの container_id は、数字のみにする必要がありますか？英字も使用できますか？">

数字と英字の両方を使用できます。

</Accordion>

<div id="sha256-and-hashed-url" />

## SHA256とハッシュ化されたURL

<div id="we-tried-to-decode-audiences-sha256-gaididfa-but-failed-can-t-sha256-be-decoded" />

<Accordion title="AudiencesでSHA256によってハッシュ化されたGAID / IDFAを復元できないのはなぜですか？">

SHA256は、元の値に復元することを前提とした仕組みではありません。パートナーとAppsFlyerがそれぞれデバイスIDをハッシュ化するための仕組みです。元のデバイスIDを保有していれば、ハッシュ化した値を照合できます。

</Accordion>

<div id="does-appsflyer-provide-nonhashed-identifiers" />

<Accordion title="ハッシュ化されていない識別子は提供されますか？">

いいえ。ハッシュ化されていないデバイスIDを利用できるのは、広告主のみです。データのプライバシーを保護するため、セグメントファイル内の広告IDはSHA256アルゴリズムでハッシュ化します。広告IDは、リクエストペイロードの`url_adid_sha256`キーで送信されます。

</Accordion>

<div id="if-all-gaids-are-hashed-how-can-the-partner-know-which-gaid-they-received" />

<Accordion title="すべてのGAIDがハッシュ化されている場合、受信したGAIDをどのように識別できますか？">

アプリから取得した元のGAIDと、AppsFlyerから取得したハッシュ化済みのGAIDがあれば、元のGAIDをSHA256でハッシュ化し、AppsFlyerから受信したハッシュ値と照合できます。

</Accordion>

<div data-zendesk-anchors="api-key-and-partner_pull_key=api%E3%82%AD%E3%83%BC%E3%81%A8%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%83%97%E3%83%AB%E3%82%AD%E3%83%BC h_01HG7Y7M665JKBJEQK5Z48KYWT=api%E3%82%AD%E3%83%BC%E3%81%A8%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%83%97%E3%83%AB%E3%82%AD%E3%83%BC h_01HG7YC3NBYN46DXCGJRBZKQ8N=what-are-the-api-key-and-testing-api-key-used-for h_01HG7YC3NB8KW79307GPATW5AH=what-is-the-partner_pull_key h_01HG7YC3NB71TV7EBKX7JH2DVB=how-and-when-does-the-partner-get-the-partner_pull_key audience-file-size-and-limitations=%E3%82%AA%E3%83%BC%E3%83%87%E3%82%A3%E3%82%A8%E3%83%B3%E3%82%B9%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA%E3%81%A8%E5%88%B6%E9%99%90 h_01HG7Z1DS1P6VDHEGDM2DMENYK=%E3%82%AA%E3%83%BC%E3%83%87%E3%82%A3%E3%82%A8%E3%83%B3%E3%82%B9%E3%83%95%E3%82%A1%E3%82%A4%E3%83%AB%E3%81%AE%E3%82%B5%E3%82%A4%E3%82%BA%E3%81%A8%E5%88%B6%E9%99%90 h_01HG7Z5PQFMJQXRF9EQ89RZRF8=is-there-a-limitation-on-segment-size h_01HG7Z5PQFBQGT9STXQ4XVEWEM=how-large-are-the-files h_01HG7Z5PQFN91RC6GDWAGDJS9V=is-there-an-upper-limit-for-device-id-rows h_01HG7Z5PQFPBJPFKD0T38AM7SK=can-we-use-a-direct-amazon-aws-pathbucket-for-the-audience-api h_01HG7Z5PQFZB6F3H917JHH8QR4=is-the-file-compressed h_01HG7Z5PQFVFA8GXVD7HND7AV1=does-the-audience-have-a-default-validity-period is-the-file-format-linebreak-separated-or-comma-separated-and-is-the-first-line-a-heading-like-%E2%80%98advertiser_id%E2%80%99=is-the-file-format-linebreak-separated-or-comma-separated-and-is-the-first-line-a-heading-like--advertiser_id h_01HG7Z5PQF349SS37F3X5ESNBH=is-the-file-format-linebreak-separated-or-comma-separated-and-is-the-first-line-a-heading-like--advertiser_id h_01HG7Z5PQFQAN19PD09GQMSF06=will-each-sync-request-have-urls-to-all-3-files-adid-email-and-phone h_01HGTJD9HQ4ZSZ1GQ9PH4NP6B5=as-a-result-of-step-3-sync-we-get-a-link-to-download-an-audience-file-is-it-possible-to-generate-and-share-such-url-templates-without-an-api-synchronization h_01HG7Z5PQFV6RZJ9PMBETRCM3G=what-do-we-need-container_id-for api-calls-responses-and-status-codes=api%E3%81%AE%E5%91%BC%E3%81%B3%E5%87%BA%E3%81%97%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B9%E3%83%86%E3%83%BC%E3%82%BF%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89 h_01HG7ZMJ4FS76K8HF7PP4PJGY3=api%E3%81%AE%E5%91%BC%E3%81%B3%E5%87%BA%E3%81%97%E3%83%AC%E3%82%B9%E3%83%9D%E3%83%B3%E3%82%B9%E3%82%B9%E3%83%86%E3%83%BC%E3%82%BF%E3%82%B9%E3%82%B3%E3%83%BC%E3%83%89 h_01HG7ZQCBXRKMRYTC8PB2YDTQ1=when-should-the-partner-return-a-response h_01HG7ZQCBXRHF78ZSBP4RZ8JE3=how-should-partners-handle-failed-requests h_01HG7ZQCBXXPZZ4V7361H43WVX=when-are-these-endpoints-being-called-by-appsflyer h_01HG7ZQCBX5GGP0KFGKZG8N27R=are-sync-requests-made-only-once-or-will-appsflyer-rerun-the-requests-later h_01HG7ZQCBXEFAYE0KJN4DTTVBG=how-often-does-appsflyer-send-out-calls-to-the-sync-endpoint h_01HG7ZQCBXC765AFJSPTE2CC6Z=if-it-has-high-traffic-can-partners-have-a-different-api-than-the-other-two-ie-routes-or-even-domain naming-rules=%E5%91%BD%E5%90%8D%E8%A6%8F%E5%89%87 h_01HG800JBTMXQS4GPEFCK64D7H=%E5%91%BD%E5%90%8D%E8%A6%8F%E5%89%87 h_01HG80352MXGGZ6KVG0REGN12Q=in-the-validate-interface-is-the-api_key-field-a-string-or-string-array h_01HG80352MYBAWEQQJT4GSR36G=in-the-create-interface-does-the-name-field-audience-name-only-need-to-support-pure-english-or-does-it-need-to-support-other-character-sets-what-are-the-validation-rules-for-names h_01HG80352MYFPQF3SZ05J58VCB=in-the-create-interface-must-container_id-be-pure-numbers-or-can-it-support-english sha256-and-hashed-url=sha256%E3%81%A8%E3%83%8F%E3%83%83%E3%82%B7%E3%83%A5%E5%8C%96%E3%81%95%E3%82%8C%E3%81%9Furl h_01HG814F103B5M3Q2K5110WDEM=sha256%E3%81%A8%E3%83%8F%E3%83%83%E3%82%B7%E3%83%A5%E5%8C%96%E3%81%95%E3%82%8C%E3%81%9Furl we-tried-to-decode-audiences-sha256-gaididfa-but-failed-can%E2%80%99t-sha256-be-decoded=we-tried-to-decode-audiences-sha256-gaididfa-but-failed-can-t-sha256-be-decoded h_01HG816BDJPN86WVFE5RM09KZ8=we-tried-to-decode-audiences-sha256-gaididfa-but-failed-can-t-sha256-be-decoded h_01HG816BDJN9WJZTDG0TG930G9=does-appsflyer-provide-nonhashed-identifiers h_01HG816BDJ7A6GMZC14RKERQB1=if-all-gaids-are-hashed-how-can-the-partner-know-which-gaid-they-received" />
