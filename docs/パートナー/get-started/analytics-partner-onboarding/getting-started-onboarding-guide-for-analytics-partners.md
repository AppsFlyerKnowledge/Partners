---
title: 分析パートナー向け ｜ 利用開始ガイド
metadata:
  keywords:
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
  created_at: '2025-04-16T13:54:22Z'
  edited_at: '2026-11-12T12:07:34Z'
  id: 34444156204689
  locale: ja
  section: Analytics partner onboarding
  section_id: 34732438397841
  url: https://support.appsflyer.com/hc/ja/articles/34444156204689
---
> **概要：** ポストバックテンプレートの設定など、分析パートナーとしてAppsFlyerと連携するための設定方法を紹介します。この記事では、利用開始までの手順、所要期間、および各手順の前提条件を説明します。

<Image align="center" alt="54150 Partners onboarding KB.png" src="https://files.readme.io/f8d8abe52561baf06cb3125d7f49760d2510aaa1ed63c6c0515d3543418dad91-34615688043409.png" />

<div id="about-the-analytics-partner-integration" />

## 分析パートナーとの連携について

AppsFlyerの分析パートナーアカウントは、分析サービスを提供する事業者向けの専用アカウントです。インストールとアプリ内イベントのポストバックデータを受信し、ユーザー行動、キャンペーンの成果、アプリのパフォーマンスを分析できます。この記事は、AppsFlyerとのパートナー連携を設定する分析サービス事業者を対象としています。

<div id="set-up-the-integration" />

## 連携の設定

**以下の手順で連携を設定します。**

<div id="step-1-account-registration-and-eligibility" />

<Accordion title="ステップ1 ｜ アカウントの登録">

1. **広告主からの招待による新しいPIDの作成：**  
   分析パートナーアカウントの登録（PIDの作成を含む）は、広告主からの招待によってのみ開始できます。<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#appsflyerへの新しいパートナーの招待">こちらのリンク</Anchor>を広告主に共有し、招待の送信を依頼してください。
2. **登録手続きの完了：**  
   招待メールに記載された手順に従って、アドネットワークの登録を完了します。   

   **注意：** 登録に使用するメールアドレスが、既存のAppsFlyerアカウントにチームメンバーまたは管理者として登録されていないことを確認してください。

</Accordion>

<div id="step-2-postback-configuration-and-profile-setup" />

<Accordion title="ステップ2 ｜ ポストバックのエンドポイントとプロフィールの設定">

1. **承認メールの受信：** 登録が承認されると、連携に必要な設定を案内するメールが届きます。
2. **ポストバックのエンドポイントの設定：** <Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-analytics-partners">分析パートナー向けポストバックマクロ</Anchor>の記事を参照し、AppsFlyerの<Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">ポストバック管理プラットフォーム</Anchor>でポストバックのエンドポイントとマクロを設定します。
3. **プロフィールの設定：**
   1. AppsFlyerのメニューバーで、自分のメールアドレス > <strong>［パートナー設定］</strong>を選択します。
   2. ［プロフィール］タブで会社情報を入力し、会社のロゴをアップロードします。
   3. <strong>［保存］</strong>をクリックして、変更を適用します。

</Accordion>

<div id="step-3-convert-account-type" />

<Accordion title="ステップ3 ｜ アカウント種別の変更">

1. **アカウント種別の変更依頼：**  
   AppsFlyerの上部メニューから、**［ヘルプ］** > <strong>［サポートへのお問い合わせ］</strong>を選択します。パートナーアシスタントウィジェットから、分析アカウントへの変更を依頼するサポートチケットを送信します。依頼には、必ず以下の情報を記載してください。
   * AppsFlyerを利用しており、貴社との協業を予定している広告主の一覧
   * 貴社の概要と、提供する主なサービスの情報
2. **内容の確認とアカウント種別の変更：** AppsFlyerが依頼内容を確認したうえで、アドネットワークアカウントを分析アカウントに変更します。

</Accordion>

<div id="faq" />

## よくある質問

<div id="can-i-change-my-current-ad-network-account-to-an-analytics-account" />

<Accordion title="現在利用しているアドネットワークアカウントを分析アカウントに変更できますか？">

いいえ。分析アカウントに変更できるのは、新規登録したPIDのみです。ここでいう新規のPIDとは、AppsFlyerにクリックやインプレッションを一度も送信していないPIDを指します。

</Accordion>

<div id="do-i-have-access-to-raw-data-export" />

<Accordion title="ローデータをエクスポートできますか？">

いいえ。分析アカウントで受信できるのは、インストールとアプリ内イベントのポストバックのみです。

</Accordion>

<div id="can-i-use-attribution-links-to-generate-traffic-for-advertisers-in-an-analytics-account" />

<Accordion title="分析アカウントで、広告主への送客にアトリビューションリンクを使用できますか？">

いいえ。分析アカウントにはアトリビューションリンクがなく、AppsFlyerにクリックやインプレッションを送信することはできません。

</Accordion>

<div data-zendesk-anchors="what-is-an-analytics-account=%E5%88%86%E6%9E%90%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%81%A8%E3%81%AE%E9%80%A3%E6%90%BA%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01JRZE65YT0KASS4T56P0HBDWA=%E5%88%86%E6%9E%90%E3%83%91%E3%83%BC%E3%83%88%E3%83%8A%E3%83%BC%E3%81%A8%E3%81%AE%E9%80%A3%E6%90%BA%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 onboarding-steps=%E9%80%A3%E6%90%BA%E3%81%AE%E8%A8%AD%E5%AE%9A h_01JRZE6BJT65Q7SQZHH1JDS6DQ=%E9%80%A3%E6%90%BA%E3%81%AE%E8%A8%AD%E5%AE%9A h_01JRZE9YJXSVZ10K582F45TME6=step-1-account-registration-and-eligibility h_01JRZE9YJY2VWM47X1254EHHQN=step-2-postback-configuration-and-profile-setup h_01JRZE9YJYYHT1XEZ0PC900Y0A=step-3-convert-account-type faq=%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F h_01JRZH0CCGQVN5Y199TCRHKYB7=%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F h_01JRZH6MH4PT29S12H0QJBECW5=can-i-change-my-current-ad-network-account-to-an-analytics-account h_01JRZH6MH4ZMJA0D8N7W3JBCSJ=do-i-have-access-to-raw-data-export h_01JRZH6MH4EXZ2MFMTYPTBFYSJ=can-i-use-attribution-links-to-generate-traffic-for-advertisers-in-an-analytics-account" />
