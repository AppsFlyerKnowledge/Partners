---
title: パートナー向け連携設定の変更依頼
metadata:
  keywords:
    - postbacks
    - integrated partner
    - view-through attribution
    - Advertisers
    - Ad Networks
    - Partners
    - SKAD
    - Advanced Privacy
    - Marketers
    - Mobile Attribution
table_of_contents: false
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Marketers
    - Mobile Attribution
    - Ad Networks
  created_at: '2021-01-28T12:40:43Z'
  edited_at: '2026-11-12T12:07:08Z'
  id: 360017189177
  locale: ja
  section: Ad network onboarding
  section_id: 6551058566033
  url: https://support.appsflyer.com/hc/ja/articles/360017189177
---
> **概要**：ポストバックやアトリビューションURLなど、AppsFlyerとの既存の連携設定の変更を依頼します。

<div id="implement-audience-feature" />

<div id="implement-incost-api" />

<div id="implement-click-signing" />

<div id="provide-the-postback-template-to-the-partner" />

<div id="add-new-dashboard-parameter" />

<div id="disable-integration" />

<div id="update-the-click-attribution-url" />

<div id="update-the-logo" />

<div id="enable-skadnetwork-postback" />

<div id="enable-advanced-privacy-postback" />

<div id="update-postback" />

<div id="enable-postbacks-retry" />

<div id="enable-sending-session-data" />

<div id="enable-uninstall" />

<div id="enable-retargeting" />

<div id="enable-rejected-postback" />

<div id="important" />

> 🚧 **重要！**
>
> AppsFlyerのポストバックやアトリビューションURLの構造を変更すると、すべてのアプリの既存・今後のキャンペーンに影響します。

一部の連携は完全に自動化されており、<Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">アドネットワーク向けの連携設定・管理画面</Anchor>から直接管理できます。これにより、作業を効率化し、変更をすばやく反映できます。

まだ自動化されていない連携の設定変更は、<Anchor target="_blank" href="https://files.readme.io/a1941313ee57c55e0b2cab3e1a4076f5faa431748037bb36ce1a0618cb09c6dd-51444772373393.gif">Partner Assistantのウィジェット</Anchor>から依頼してください。**依頼を送信するには：**

1. AppsFlyerの任意のページの右上で、ヘルプアイコンをクリックします。
2. ウィジェットで、以下の順に選択します。  
   **［Contact our team（担当チームに問い合わせ）］** > **［(2) I would like to understand or update my integration（連携内容の確認・変更）］** > **［(1) Update my integration（連携設定の変更）］**。
3. <strong>［Advanced privacy or SKAD mode（高プライバシーモードまたはSKADモード）］</strong>または<strong>［Default mode（通常モード）］</strong>を選択します。
4. 以下の表に従って、依頼に必要な情報を入力します。

| 依頼内容 | 詳細 | 必要事項 |
| --- | --- | --- |
| ブロックされたイベントのポストバックの有効化 | 不正または検証ルールへの不適合によりブロックされたインストールやアプリ内イベントのポストバックを送信できるようにします。 | **有効にするには：**<ol><li><Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">「アドネットワーク向け ｜ 管理画面での連携設定と管理」</Anchor>の手順に従い、AppsFlyer管理画面でブロックされたイベントのポストバックを設定します。</li><li>通常のポストバックテンプレート（インストール / アプリ内イベント）に、以下のブロック情報のパラメータを追加してください。<ul><li>`{is-rejected}`</li></ul></li></ol>`* {blocked-reason}`<br />`* {blocked-sub-reason}`<br />`* {blocked-reason-value}`<br />`3. 通常のインストールポストバックとアプリ内イベントポストバックの両方に、ブロック情報のパラメータをいずれか追加すると、ブロックされたインストール / アプリ内イベントのポストバックが有効になります。`<br /><br />`問題が発生した場合や、ポストバック管理画面にアクセスできない場合は、以下の手順を実行します。`<br /><br />`1. ウィジェットで**［Default mode（通常モード）］**を選択します。`<br />`2. チケットの件名に「Enable rejected postback」と入力します。`<br />`3. 以下の情報を提供します。`<br />`* 自社のPIDまたはログインユーザー名`<br />`* ［推奨］マクロis-rejected},{blocked-reason},{blocked-sub-reason},{blocked-reason-value}`に対応する、受信側のパラメータ名（自社の技術チームで定義）<ul><li>パラメータを追加するポストバックの種類（インストール、アプリ内イベント、または両方）</li></ul> |
| リターゲティングの有効化 | リターゲティング施策を計測できるようにします。<br />AppsFlyerは、リターゲティングキャンペーンかどうか、およびコンバージョンの種類（リアトリビューションまたはリエンゲージメント）を識別するため、ポストバックで以下のマクロを提供します。<ul><li>`is-retarget`</li><li>`retargeting_conversion_type`</li></ul><Anchor target="_blank" href="/marketers/ja/docs/retargeting-attribution-guide">リターゲティングの詳細。</Anchor> | **有効にするには：**<ol><li><Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">「アドネットワーク向け ｜ 管理画面での連携設定と管理」</Anchor>の手順に従い、AppsFlyer管理画面でポストバック（インストール / アプリ内イベント）を設定します。</li><li>以下のパラメータを追加して設定を保存すると、AppsFlyerのバックエンドにある「enable retargeting」トグルが自動的にオンになります。<ul><li>`{is-retarget}`</li></ul></li></ol>`* {retargeting-conversion-type}`<br /><br />問題が発生した場合や、ポストバック管理画面にアクセスできない場合は、以下の手順を実行します。<ol><li>ウィジェットで<strong>［Default mode（通常モード）］</strong>を選択します。</li><li>チケットの件名に「Enable Retargeting」 と入力します。</li><li>以下の情報を提供します。<ul><li>自社のPIDまたはログインユーザー名</li><li>［推奨］マクロ`is-retarget`と`retargeting_conversion_type`に対応する、受信側のパラメータ名（自社の技術チームで定義）</li><li>パラメータを追加するポストバックの種類（インストール、アプリ内イベント、または両方）</li><li>リエンゲージメントイベントのポストバックが必要かどうかを記載してください。リエンゲージメントイベントとは、リターゲティング広告をクリックした後、インストール済みのアプリを最初に起動することです。</li></ul></li></ol> |
| アンインストール計測の有効化 | `af_uninstall`アプリ内イベントのポストバックを受信し、アンインストールを計測できるようにします。 | **有効にするには：**<ol><li>ウィジェットで<strong>［Default mode（通常モード）］</strong>を選択します。</li><li>チケットの件名に「Enable af\_uninstall in-app event postback」と入力します。</li><li>自社のPIDまたはログインユーザー名を提供します。</li></ol> |
| セッションデータの送信の有効化 | `af_app_opened`アプリ内イベントのデータを共有できるようにします。<br /><br /><Anchor target="_blank" href="/marketers/ja/docs/measure-sessions">セッションデータの詳細。</Anchor> | **有効にするには：**<ol><li>ウィジェットで<strong>［Default mode（通常モード）］</strong>を選択します。</li><li>チケットの件名に「Enable af\_app\_opened postback」と入力します。</li><li>自社のPIDまたはログインユーザー名を提供します。</li></ol> |
| ポストバックの再送の有効化 | 送信に失敗したポストバックを、複数回再送できるようにします。  <br />ポストバックIDを識別するには、`postback-id`マクロを使用します。<br /><br /><Anchor target="_blank" href="/partners/ja/docs/postback-retries">ポストバックの再送の詳細。</Anchor> | **有効にするには：**<ol><li>ウィジェットで<strong>［Default mode（通常モード）］</strong>を選択します。</li><li>チケットの件名に「Enable Postbacks Retry」と入力します。</li><li>以下の情報を提供します。<ul><li>自社のPIDまたはログインユーザー名</li><li>`postback-id`マクロに対応する、受信側のパラメータ名</li></ul></li></ol> |
| ポストバックの更新 | 現在のポストバックの構造を変更します。たとえば、パラメータの追加・削除や、送信先URLの変更などです。<br /><br /><Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-ad-networks">ポストバックとマクロの詳細。</Anchor> | <Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">「アドネットワーク向け ｜ 管理画面での連携設定と管理」</Anchor>の手順に従い、AppsFlyer管理画面でポストバック（インストール / アプリ内イベント）を設定します。<br /><br />問題が発生した場合や、ポストバック管理画面にアクセスできない場合は、以下の手順を実行します。<ol><li>ウィジェットで［Default mode（通常モード）］を選択します。</li><li>チケットの件名に「Update postback」と入力します。</li><li>以下の情報を提供します。</li></ol><ul><li>自社のPIDまたはログインユーザー名</li><li>利用可能なマクロを使用した、新しいポストバックの構造</li></ul> |
| 高プライバシーモード（AP）のポストバックの有効化 | 広告主のデータ共有ポリシーに対応するため、高プライバシーモード（AP）の連携を設定します。<br /><br /><Anchor target="_blank" href="/partners/ja/docs/advanced-privacy-guide-postback-macros-for-ad-networks">高プライバシーモード（AP）のポストバックの詳細。</Anchor> | **有効にするには：**<ol><li>AppsFlyer管理画面で、<Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">高プライバシーモード（AP）のポストバックの設定手順</Anchor>に従って設定します。</li><li><Anchor target="_blank" href="/partners/ja/docs/advanced-privacy-guide-postback-macros-for-ad-networks#click-url-requirements">アトリビューションリンクにすべての必須パラメータが含まれていること</Anchor>を確認します。</li></ol>問題が発生した場合や、アトリビューションリンクのテンプレートにパラメータを追加する必要がある場合は、以下の手順を実行します。<ol><li>ウィジェットで<strong>［Advanced privacy or SKAD mode（高プライバシーモードまたはSKADモード）］</strong>を選択します。</li><li>チケットの件名に「Enable Advanced Privacy postback」と入力します。</li><li>以下の情報を提供します。<ul><li>自社のPIDまたはログインユーザー名</li><li>利用可能なマクロを使用した、高プライバシーモード（AP）のポストバックの構造</li><li>リンクを更新する場合：新しいパラメータと、対応するマクロ</li></ul></li></ol> |
| SKAdNetworkポストバックの有効化 | SKAdNetwork連携を設定し、AppsFlyerがデコードしたデータをポストバックで受信できるようにします。<br /><br /><Anchor target="_blank" href="/partners/ja/docs/skan-integration-guide-for-ad-networks">SKAdNetworkポストバックの詳細。</Anchor> | **有効にするには：**<br /><br />AppsFlyer管理画面で、<Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">SKAdNetworkポストバックの設定手順</Anchor>に従って設定します。<br /><br />問題が発生した場合は、以下の手順を実行します。<ol><li>ウィジェットで<strong>［Advanced privacy or SKAD mode（高プライバシーモードまたはSKADモード）］</strong>を選択します。</li><li>チケットの件名に「Enable Advanced Privacy postback」と入力します。</li><li>以下の情報を提供します。<ul><li>自社のPIDまたはログインユーザー名</li><li>KBに記載された利用可能なマクロを使用した、SKAdNetworkポストバックの構造</li><li>AppleのSKAdNetwork ID</li></ul></li></ol> |
| ロゴの更新 | ロゴを追加するか、現在のロゴを差し替えます。 | **ロゴを更新するには：**<ol><li>200×50ピクセルの背景が透明なPNG形式で、ロゴファイルを準備します。</li><li>AppsFlyer管理画面にログインします。</li><li>右上のメールアドレスをクリックし、<strong>［Partner setup（パートナー設定）］</strong>を選択します。</li><li><strong>［Profile（プロフィール）］</strong>タブ > <strong>［Company logo（会社ロゴ）］</strong>に移動します。</li><li><strong>［Upload（アップロード）］</strong>アイコンをクリックします。</li><li>ロゴファイルを選択し、確定します。</li><li>ページ下部の<strong>［Save（保存）］</strong>をクリックします。ロゴはすぐに更新されます。</li></ol> |
| クリックアトリビューションURLの更新 | 広告主が自社とのキャンペーンで使用するクリックアトリビューションURLを更新します。  <br /><Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">アトリビューションリンクの詳細</Anchor>。 | <Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">「アドネットワーク向け ｜ 管理画面での連携設定と管理」</Anchor>の手順に従い、AppsFlyerのポストバック管理画面でアトリビューションURLを設定します。<br /><br />問題が発生した場合や、ポストバック管理画面にアクセスできない場合は、以下の手順を実行します。<ol><li>ウィジェットで［Default mode（通常モード）］を選択します。</li><li>チケットの件名に「Update click attribution URL」と入力します。</li><li>以下の情報を提供します。</li></ol><ul><li>自社のPIDまたはログインユーザー名</li><li>新しいパラメータと、対応するマクロ</li></ul>クリックアトリビューションURLの更新後、広告主に更新後のアトリビューションリンクURLの提供を依頼してください。 |
| 連携の無効化 | 連携を無効にすると、その連携に対してインストールとアプリ内イベントがアトリビューションされなくなります。また、連携はPartner Marketplaceから削除され、広告主には表示されなくなります。ただし、管理者やユーザーは引き続きアカウントにアクセスでき、過去に収集したアトリビューションデータもすべて利用できます。<br /><br />**注意：** 無効にする前に、広告主がその連携の利用を停止していることを確認してください。 | **連携を無効にするには：**<ol><li>ウィジェットで<strong>［Default mode（通常モード）］</strong>を選択します。</li><li>チケットの件名に「Disable integration」と入力します。</li><li>以下の情報を提供します。<ul><li>自社のPIDまたはログインユーザー名</li><li>無効にする連携の種類（インストール、アプリ内イベント、または両方）</li></ul></li></ol> |
| 管理画面への新しいパラメータの追加 | 広告主がAppsFlyer管理画面で特定のパラメータを入力し、その値をポストバックで受信できるようにします。 | **管理画面に新しいパラメータを追加するには：**<ol><li>ウィジェットで<strong>［Default mode（通常モード）］</strong>を選択します。</li><li>チケットの件名に「Add new dashboard parameter」と入力します。</li><li>以下の情報を提供します。<ul><li>自社のPIDまたはログインユーザー名</li><li>管理画面に追加する新しいパラメータ名</li><li>受信側のパラメータ名（インストールまたはアプリ内イベントのポストバックで受信する場合）</li><li>［推奨］広告主のAppsFlyer管理画面で、パラメータ入力欄の横にツールチップとして表示する説明</li></ul></li></ol> |
| ポストバックテンプレートの確認 | 現在のインストールポストバックまたはアプリ内イベントポストバックのテンプレートを確認します。 | <Anchor target="_blank" href="/partners/ja/docs/self-serve-integration-management-for-ad-networks">「アドネットワーク向け ｜ 管理画面での連携設定と管理」</Anchor>の手順に従い、AppsFlyer管理画面でポストバックテンプレートを確認します。<br /><br />ポストバック管理画面にアクセスできない場合は、以下の手順を実行します。<ol><li>ウィジェットで［Default mode（通常モード）］を選択します。</li><li>チケットの件名に「Provide postback template」と入力します。</li><li>以下の情報を提供します。</li></ol><ul><li>自社のPIDまたはログインユーザー名</li><li>確認したいポストバックの種類（インストール、アプリ内イベント、または両方）</li></ul> |
| クリック署名の実装 | クリックに署名検証を追加し、不正に伴う責任を負うリスクや、不正クリックが自社のアドネットワークにアトリビューションされることを防ぎます。 | 自社側でのクリック署名の実装は、<Anchor target="_blank" href="/partners/ja/docs/click-signing-for-ad-networks">こちらの手順</Anchor>に従ってください。<br />ご不明な点がある場合：<ol><li>ウィジェットで<strong>［Default mode（通常モード）］</strong>を選択します。</li><li>チケットの件名に「Click signing」と入力します。</li><li>自社のPIDまたはログインユーザー名を提供します。</li></ol> |
| inCost APIの実装 | アドネットワークパートナーは、inCost APIでコストデータをAppsFlyerに送信できます。 AppsFlyerはデータを取り込んで処理し、広告主やパートナーが管理画面とレポートで利用できるようにします。 | **inCost APIを実装するには：**<ol><li>ウィジェットで「<strong>3. I would like to learn more about Appsflyer features&capability（AppsFlyerの機能について知りたい）」</strong>を選択します。</li><li>ウィジェットで「<strong>4. Enabling cost measurement（コスト計測の有効化）」</strong>を選択します。</li><li>チケットの件名に「inCost API integration」と入力します。</li><li>以下の情報を提供します。</li></ol><ul><li>自社のPIDまたはログインユーザー名</li></ul> |
| Audiencesの連携 | Audiences連携により、顧客のオーディエンスセグメントデータを簡単かつ継続的に受信し、セグメントに合わせたキャンペーンを配信できます。 | **Audiencesを連携するには：**<ol><li>ウィジェットで「<strong>3. I would like to learn more about Appsflyer features&capability（AppsFlyerの機能について知りたい）」</strong>を選択します。</li><li>ウィジェットで「<strong>1.Audiences」</strong>を選択します。</li><li>チケットの件名に「Audience integration」と入力します。</li><li>以下の情報を提供します。</li></ol><ul><li>自社のPIDまたはログインユーザー名</li><li>Audiences連携の紹介元の広告主名</li></ul> |
