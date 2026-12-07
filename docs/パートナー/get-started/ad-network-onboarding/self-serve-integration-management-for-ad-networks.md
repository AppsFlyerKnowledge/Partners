---
title: アドネットワーク向け ｜ 管理画面での連携設定と管理
metadata:
  keywords:
    - postbacks
    - Ad Networks
    - Partners
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Mobile Attribution
    - Ad Networks
  created_at: '2021-03-15T10:03:41Z'
  edited_at: '2026-11-12T12:07:13Z'
  id: 360018512658
  locale: ja
  section: Ad network onboarding
  section_id: 6551058566033
  url: https://support.appsflyer.com/hc/ja/articles/360018512658
---
> **概要**：AppsFlyer管理画面から、連携の設定と管理を行います。

<Embed title="アドネットワーク向け ｜ 管理画面での連携設定と管理" typeOfEmbed="iframe" url="https://fast.wistia.com/embed/iframe/9kvwrhnzjo" providerUrl="https://fast.wistia.com" />

<div id="prerequisites" />

## **事前準備：**

* アトリビューションリンクやポストバックを管理するには、AppsFlyerのログイン情報（ユーザー名とパスワード）が必要です。<Anchor target="_blank" href="/partners/ja/docs/getting-started-onboarding-guide-for-ad-networks">パートナーアカウントを作成</Anchor>するには、AppsFlyerをご利用の顧客（広告主）に<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#appsflyerへの新しいパートナーの招待">招待を依頼</Anchor>してください。
* アトリビューションリンクと通常のポストバックの管理機能は、2022年2月1日より後に登録したパートナーのみ利用できます。
* ポストバックを受信できるよう、自社サーバーが以下の条件を満たしていることを確認してください。
  * AppsFlyerのサーバーの<Anchor target="_blank" href="/marketers/ja/docs/appsflyer-server-ip-address-ranges-allowlisting">IPアドレス</Anchor>をファイアウォールやセキュリティシステムの許可リストに追加し、自社のエンドポイントと通信できるようにすること。
  * TLSのバージョン：TLS 1.1、TLS 1.2以降。<Anchor target="_blank" href="/marketers/ja/docs/appsflyer-https-ssl-encryption-policy-support#送信メッセージappsflyerがクライアントとなる場合">一覧に記載された暗号スイート</Anchor>を使用すること。
  * ポート：80、443
* ![AppsFlyerAdmin_us-en.png](https://files.readme.io/d67fdedd94c56e8da776e590b12883503f47d36f0d58b996c4c64cc5d0e9c675-16281491712785.png) このセクションへのアクセスと管理は、管理者ユーザーのみ行えます。

<div id="note" />

<div id="partner-details" />

<div id="accessing-integration-management" />

## 連携管理画面へのアクセス

1. AppsFlyerのパートナーアカウントにログインします。
2. 右上のドロップダウンメニュー > <strong>［Postback Management（ポストバック管理）］</strong>をクリックします。

<div id="attribution-link" />

## アトリビューションリンク

アトリビューションリンクは、連携の中で最も重要な要素です。アトリビューションリンクは、ユーザーの広告へのエンゲージメントをAppsFlyerに通知するために使用します。広告のリンク先としてアトリビューションリンクを設定するため、ユーザーが広告をクリックすると、アトリビューションリンクがクリックされます。

アトリビューションリンクの設定は必須です。

**アトリビューションリンクを設定するには：**

1. <strong>［Attribution link（アトリビューションリンク）］</strong>タブで、リンクに含めるパラメータを追加します。

   * **［Parameter name（パラメータ名）］：** AppsFlyerの画面に表示されるパラメータ名です。
   * **［Your macro（自社のマクロ）］：** パラメータに値を設定するマクロを追加します。
   * **［Include（リンクに含める）］：** チェックボックスをオンにすると、パラメータがリンクに含まれます。

   <div id="important" />

   > 🚧 **重要！**
   >
   > * キャンペーンや広告に関するパラメータを追加し、キャンペーンのパフォーマンスについて、より充実したデータを提供してください。
   > * <strong>Site ID（サイトID）</strong>は必須パラメータです。
   > * 広告主は、このリンクを基に特定のアプリとの連携を設定し、必要に応じてパラメータを追加できます。
   > * アプリID、ルックバック期間、パートナーIDはリンクに自動的に追加されるため、このテンプレートに追加する必要はありません。

2. <strong>［任意］</strong>AppsFlyerが提供していない独自のパラメータを追加します。
3. リンクのプレビューで、設定がすべて正しいことを確認します。
4. <strong>［Save（保存）］</strong>をクリックします。

<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">アトリビューションリンクと使用可能なパラメータの詳細</Anchor>。

問題が発生した場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantのウィジェット</Anchor>からお問い合わせください。

<div id="default-postback" />

## 通常のポストバック

ポストバックは、マクロを含むURLです。コンバージョンが発生するたびに、AppsFlyerがマクロを実際の値に置き換え、自社サーバーにリアルタイムで送信します。自社ネットワークのコンバージョンに加え、設定によっては他社ネットワークのコンバージョンも対象になります。

**通常のポストバックを設定するには：**

1. **送信先のURL**を入力します。ポストバックは、これらのエンドポイントに送信されます。インストール用、アプリ内イベント用、またはその両方のURLを入力します。連携を有効にするには、少なくともインストールポストバックのURLが必要です。
2. ポストバックにパラメータを追加します。

   * **［Parameter name（パラメータ名）］：** AppsFlyerの画面に表示されるパラメータ名です。
   * **［Your receiving parameter（受信側のパラメータ）］：** 自社側で値を受け取る、対応するパラメータです。
   * **［Parameter value（パラメータ値）］**（一部のパラメータで利用可能）：値の形式を選択します。たとえば、真偽値を「true」 / 「false」で受け取るか、1 / 0で受け取るかを選択できます。
   * **［Install（インストール）］：** チェックボックスをオンにすると、インストールポストバックにパラメータが含まれます。
   * **［In-app event（アプリ内イベント）］：** チェックボックスをオンにすると、アプリ内イベントポストバックにパラメータが含まれます。

   <Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-ad-networks">ポストバックマクロの全一覧</Anchor>

   <div id="important-1" />

   > 🚧 **重要！**
   >
   > * 正当なイベントのポストバックと、ブロックされたイベントのポストバックを区別できるよう、<Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-ad-networks#インストールアプリ内イベント拒否されたイベントのマクロ">ブロックされたイベントのポストバック用マクロ</Anchor>を設定してください。
   > * ブロックされたインストール / アプリ内イベントのポストバックを有効にするには、通常のポストバックテンプレートに以下のパラメータを追加します。
   >   * `is-rejected`
   >   * `blocked-reason`
   >   * `blocked-sub-reason`
   >   * `blocked-reason-value`  
   >     **注意：** 高プライバシーモード（AP）のポストバックが有効な場合は、APのテンプレートにも上記のパラメータを追加してください。

3. ［任意］**独自のパラメータ：** ポストバックに含める自社独自のパラメータを設定します。
4. ポストバックテンプレートのプレビューで、設定がすべて正しいことを確認します。
5. <strong>［Save（保存）］</strong>をクリックします。

<Anchor target="_blank" href="/marketers/ja/docs/in-app-event-postback-configuration">ポストバックの補足情報と例。</Anchor>

問題が発生した場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantのウィジェット</Anchor>をご利用ください。

<div id="advanced-privacy-and-skan-postbacks" />

## 高プライバシーモード（AP）とSKANのポストバック

高プライバシーモード（AP）とSKANのポストバックを設定するには、先にアトリビューションリンクと通常のポストバックを作成する必要があります。

**ポストバックを管理するには：**

1. ポストバックの種類を選択します。
   * <Anchor target="_blank" href="/partners/ja/docs/advanced-privacy-guide-postback-macros-for-ad-networks">高プライバシーモード（AP）</Anchor>のポストバック。
   * <Anchor target="_blank" href="/partners/ja/docs/skan-integration-guide-for-ad-networks">SKAdNetwork</Anchor>のポストバック。
2. 設定用のビルダーを有効にします。
3. <strong>［SKAdNetworkポストバックを設定する場合のみ］</strong>SKAdNetwork IDを入力します。この項目は必須です。有効なIDを入力しないと設定を保存できません。
4. **送信先のURL**を入力します。ポストバックは、これらのエンドポイントに送信されます。インストール用、アプリ内イベント用、またはその両方のURLを入力します。
5. ポストバックのパラメータを追加します。

   * **［Parameter name（パラメータ名）］：** AppsFlyerの画面に表示されるパラメータ名です。
   * **［Your receiving parameter（受信側のパラメータ）］：** 自社側で値を受け取る、対応するパラメータです。
   * **［Parameter value（パラメータ値）］**（一部のパラメータで利用可能）：値の形式を選択します。たとえば、真偽値を「true」 / 「false」で受け取るか、1 / 0で受け取るかを選択できます。
   * **［Install（インストール）］：** チェックボックスをオンにすると、インストールポストバックにパラメータが含まれます。
   * **［In-app event（アプリ内イベント）］：** チェックボックスをオンにすると、アプリ内イベントポストバックにパラメータが含まれます。

   <Anchor target="_blank" href="/partners/ja/docs/skan-integration-guide-for-ad-networks#appsflyerからデータを受信する">SKAdNetworkポストバックマクロ</Anchor>の一覧

   <Anchor target="_blank" href="/partners/ja/docs/advanced-privacy-guide-postback-macros-for-ad-networks#advanced-privacy-postback-specification">高プライバシーモード（AP）のポストバックマクロ</Anchor>の一覧

   <div id="important-2" />

   > 🚧 **重要！**
   >
   > * ブロックされたインストール / アプリ内イベントのポストバックを有効にするには、通常のポストバックテンプレートに以下のパラメータを追加します。
   >   * `is-rejected`
   >   * `blocked-reason`
   >   * `blocked-sub-reason`
   >   * `blocked-reason-value`
   > * 高プライバシーモード（AP）でブロックされたイベントのポストバックを有効にするには、まず、[通常のポストバック](/docs/self-serve-integration-management-for-ad-networks#通常のポストバック)に上記のパラメータを追加する必要があります。
   > * 通常のポストバックと、高プライバシーモード（AP）のポストバック（有効な場合）の両方に上記のパラメータを追加すると、ブロックされたインストール / アプリ内イベントのポストバックが有効になります。

6. ［任意］**独自のパラメータ：** ポストバックに含める自社独自のパラメータを設定します。
7. ポストバックテンプレートのプレビューで、設定がすべて正しいことを確認します。
8. <strong>［Save（保存）］</strong>をクリックします。  
   ポストバックを保存すると、変更がすぐに反映される点に注意してください。

問題が発生した場合は、<Anchor target="_blank" href="https://af-static-content.s3.eu-west-1.amazonaws.com/marketplace/static/logo/Help_GIF_Final-min.gif">Partner Assistantのウィジェット</Anchor>からお問い合わせください。

<div data-zendesk-anchors="prerequisites=%E4%BA%8B%E5%89%8D%E6%BA%96%E5%82%99 h_01KZTVV00EB224GJD5F7VBP071=%E4%BA%8B%E5%89%8D%E6%BA%96%E5%82%99 accessing-integration-management=%E9%80%A3%E6%90%BA%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01H9FCSTYR157CCJWTYSNE9JQ0=%E9%80%A3%E6%90%BA%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 attribution-link=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF h_01H9FCSTYR6HRSF9F8KCR4B3X7=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF h_01H9FCSTYR4Q1985DTHNE1M1CC=%E9%87%8D%E8%A6%81 default-postback=%E9%80%9A%E5%B8%B8%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01H9FCSTYR2WX0M0ZW3B22EKBM=%E9%80%9A%E5%B8%B8%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01H9FCSTYSEP367WAAKCFHZT58=%E9%87%8D%E8%A6%81-1 advanced-privacy-and-skan-postbacks=%E9%AB%98%E3%83%97%E3%83%A9%E3%82%A4%E3%83%90%E3%82%B7%E3%83%BC%E3%83%A2%E3%83%BC%E3%83%89ap%E3%81%A8skan%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01H9FCSTYSRKBMYR2BYNQJJKVM=%E9%AB%98%E3%83%97%E3%83%A9%E3%82%A4%E3%83%90%E3%82%B7%E3%83%BC%E3%83%A2%E3%83%BC%E3%83%89ap%E3%81%A8skan%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01H9FCSTYSEJD59AWCFNXDZMYW=%E9%87%8D%E8%A6%81-2" />
