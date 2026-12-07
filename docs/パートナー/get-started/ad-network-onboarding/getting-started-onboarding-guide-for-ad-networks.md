---
title: アドネットワーク向け ｜ AppsFlyerの利用開始ガイド
metadata:
  keywords:
    - Ad Network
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
  created_at: '2019-03-28T08:41:59Z'
  edited_at: '2026-11-12T12:07:03Z'
  id: 360001300998
  locale: ja
  section: Ad network onboarding
  section_id: 6551058566033
  url: https://support.appsflyer.com/hc/ja/articles/360001300998
---
> **概要：** アトリビューションリンクとポストバックの連携を設定・テストし、AppsFlyerとの連携を完了します。このガイドでは、連携の手順、所要時間、各手順を進めるための前提条件を確認できます。

<Image align="center" alt="AdNetworks_-_Onboarding__2_.png" src="https://files.readme.io/33217648d1f5c1ef327871b9b2ccfaadb6b9ae34fb2645ffcfbe187c378dd054-30603793569297.png" />

<div id="what-is-appsflyer" />

## AppsFlyerとは

モバイルアトリビューションをリードするAppsFlyerは、アドネットワークの皆様を連携済みパートナーとして歓迎します。この記事は、AppsFlyerのパートナー登録を完了したアドネットワークを対象としています。パートナー登録を希望する場合は、<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#appsflyerへの新しいパートナーの招待">AppsFlyerをご利用の顧客（広告主）に、登録への招待を依頼してください。</Anchor>

<div id="ad-network-onboarding" />

## アドネットワークの利用開始までの流れ

連携に必要な手順と所要時間の目安は、この記事の<strong>「利用開始の手順」</strong>に記載しています。

連携により、以下が可能になります。

* AppsFlyerが、自社のエンゲージメント（クリックとインプレッション）を記録します。 <Anchor target="_blank" href="/marketers/ja/docs/appsflyer-attribution-model">AppsFlyerのアトリビューションモデル</Anchor>に従って、エンゲージメントのアトリビューションを行います。
* 自社が指定した形式のポストバックが、自社のエンドポイントに送信されます。
* クリック署名、Protect360、Data Lockerなど、AppsFlyerの機能を利用できます。

<div id="if-you-need-help" />

<Accordion title="サポートが必要な場合">

* パートナー向けの<Anchor target="_blank" href="/partners/ja/docs/integrated-partners-faq">よくある質問</Anchor>を確認してください。
* <Anchor target="_blank" href="/partners/ja/docs/integration-requests-for-partners">連携設定の変更依頼</Anchor>の記事を参照してください。

</Accordion>

以下の点にご留意ください。

* この記事の所要時間は、これまでのアドネットワークとの連携実績に基づく目安です。連携内容はアドネットワークごとに異なるため、実際の所要時間も変わります。
* AppsFlyerは、多くの<Anchor target="_blank" href="/partners/ja/docs/platforms-for-ad-networks">パフォーマンス広告向けプラットフォーム</Anchor>に対応しています。一覧にあるプラットフォームを利用している場合は、連携前にプラットフォーム固有の手順を確認してください。

<div id="onboarding-steps" />

## 利用開始の手順

**AppsFlyerと連携するには**、次の手順を実行します。

1. [パート1の「連携設定とテスト」を完了します。](/docs/getting-started-onboarding-guide-for-ad-networks#パート1--連携設定とテスト)
2. [パート2の「広告主のアプリを使ったテスト」を完了します。](/docs/getting-started-onboarding-guide-for-ad-networks#パート2--広告主のアプリを使ったテスト)
3. [パート3の「AppsFlyer管理画面とレポート機能の利用」を完了します。](/docs/getting-started-onboarding-guide-for-ad-networks#パート3--appsflyer管理画面とレポート機能の利用)

<div id="part-1-integration-and-testing" />

### パート1 ｜ 連携設定とテスト

<table><thead><tr><th>作業内容</th><th>所要時間（分）</th></tr></thead><tbody><tr><td>登録の承認と、必須の連携手順の実施を案内するメールが届くまでお待ちください。</td><td>--</td></tr><tr><td colspan="2"> <strong>必須の連携手順</strong> </td></tr><tr><td> <a href="./self-serve-integration-management-for-ad-networks#アトリビューションリンク" target="_blank">アトリビューションリンクの指定</a>：アトリビューションリンクは、マクロを含むURLです。ユーザーがリンクをクリックするたびに、自社側でマクロを実際の値に置き換えてAppsFlyerに送信します。 <br/>注意！ AppsFlyerが対応しているパフォーマンス広告ネットワーク向けプラットフォームを利用している場合は、提供されているプラットフォーム固有の手順を確認する必要があります。<a href="./platforms-for-ad-networks" target="_blank">パフォーマンス広告ネットワーク向けプラットフォームのガイド</a>を参照してください。 </td><td>60</td></tr><tr><td> <a href="./self-serve-integration-management-for-ad-networks#通常のポストバック" target="_blank">ポストバックマクロの指定</a>：ポストバックはマクロを含むURLです。コンバージョンが発生するたびに、AppsFlyerがマクロを実際の値に置き換え、自社サーバーにリアルタイムで送信します。</td><td>60</td></tr><tr><td>提供されたログイン情報を使って、<a href="https://hq1.appsflyer.com/auth/login" target="_blank">AppsFlyer管理画面</a>にログインします。 </td><td> </td></tr><tr><td><p>会社ロゴをアップロードします。ロゴは200×50ピクセルの背景が透明なPNG形式にしてください。 </p><ol><li>AppsFlyerのメニューバーで、メールアドレス &gt; <strong>［Partner Setup（パートナー設定）］</strong>を選択します。 </li><li> <strong>［Profile（プロフィール）］</strong>タブで、会社ロゴをアップロードします。 </li><li> <strong>［Save（保存）］</strong>をクリックします。</li></ol></td><td>5</td></tr><tr><td><p>AppsFlyerのテストアプリで連携をテストします。</p><ul><li><a href="./android-integration-testing-for-ad-networks" target="_blank">Android</a></li><li><a href="./ios-integration-testing-for-ad-networks" target="_blank">iOS</a></li></ul></td><td>10</td></tr><tr><td colspan="2"><strong>任意の連携手順</strong></td></tr><tr><td>［iOS］広告主がAppsFlyerの高プライバシー一括設定（AAP）を必要とする場合は、<a href="./self-serve-integration-management-for-ad-networks#高プライバシーモードapとskanのポストバック" target="_blank">高プライバシーモード（AP）</a>の連携を完了します。</td><td>60</td></tr><tr><td>［iOS］SKAdNetworkキャンペーンを実施する場合は、<a href="./self-serve-integration-management-for-ad-networks#高プライバシーモードapとskanのポストバック" target="_blank">SKAdNetwork連携</a>を完了します。 </td><td>60</td></tr><tr><td><h4><strong><span id="authorized-agencies"></span>承認済み代理店</strong></h4><p>自社のネットワーク連携を使ったキャンペーン運用を承認する代理店のリストを作成・管理します。セキュリティセンターの<a href="./set-up-your-list-of-authorized-agencies" target="_blank"><strong>［Authorized agencies（承認済み代理店）］</strong></a>セクションに、代理店ID（af_prt）を入力して設定します。代理店IDは、代理店から自社に連絡して提供してもらう必要があります。</p></td><td>2</td></tr><tr><td colspan="2"><p><strong>任意の機能と検討事項</strong><br/> </p><p>広告主の要件に応じて、連携やオプションの実装を検討してください。</p></td></tr><tr><td>自社のパートナー識別子を使った不正クリックの送信を防ぐため、<a href="./click-signing-for-ad-networks" target="_blank">クリック署名</a>を実装します。 </td><td>60+</td></tr><tr><td>広告主がProtect360または検証ルールを実装している場合は、<a href="./postback-macros-for-ad-networks#インストールアプリ内イベント拒否されたイベントのマクロ" target="_blank">ブロックされたアトリビューションのポストバック</a>を追加します。</td><td>15</td></tr><tr><td>APIでコストデータをAppsFlyerに送信します。 <a href="./incost-api-for-ad-networks" target="_blank">InCost API</a>を参照してください。</td><td>60+</td></tr><tr><td> <a href="/marketers/ja/docs/retargeting-attribution-guide" target="_blank">リターゲティング連携</a>。</td><td>15</td></tr><tr><td> <a href="/marketers/ja/docs/measure-view-through-engagements" target="_blank">ビュースルーアトリビューションの連携</a>。</td><td>15</td></tr></tbody></table>

<div id="part-2-test-using-advertiser-apps" />

### パート2 ｜ 広告主のアプリを使ったテスト

このパートでは、広告主が所有するアプリを使って連携をテストします。そのため、広告主に連絡し、このパートの一部の手順を実施するよう依頼する必要があります。このパートで「広告主」と記載している箇所には、広告主に代わって業務を行う代理店も含まれます。

| 作業担当 | 作業内容 | 所要時間（分） |
| --- | --- | --- |
| 広告主 | <Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#integration-tab">［Activate partner（パートナーを有効にする）］</Anchor>をオンにします。<br /><br />オンにすると、AppsFlyerは自社経由のエンゲージメントをアトリビューションの候補として扱います。 | 2 |
| 広告主 | <Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#アドネットワークの権限">アドネットワークへの権限付与*</Anchor>を行い、自社のチームメンバーを追加します。<br /><br />権限を有効にすると、自社のAppsFlyer管理画面でアプリのパフォーマンスデータを確認できます。追加されたチームメンバーのみ、データにアクセスできます。 | 2 |
| アドネットワーク | <Anchor target="_blank" href="/marketers/ja/docs/user-management#creating-users">自社アカウントにチームメンバーを追加</Anchor>します。 | 2 |
| 広告主（管理者） | <Anchor target="_blank" href="/marketers/ja/docs/registering-test-devices">テストデバイスを登録</Anchor>します。広告主に、自社に代わって登録するよう依頼してください。 | 3 |
| アドネットワーク | <Anchor target="_blank" href="/partners/ja/docs/test-marketer-campaign-integration-with-the-ad-network">広告主のアプリを使って連携をテストします。</Anchor> | 60 |

<div id="part-3-appsflyer-dashboard-and-reporting-options" />

### パート3 ｜ AppsFlyer管理画面とレポート機能の利用

| 利用方法 |
| --- |
| <Anchor target="_blank" href="/partners/ja/docs/integrated-partners-dashboard">パートナー管理画面を利用</Anchor>します。 |
| アドネットワーク向けの<Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners">Data Locker</Anchor>を使い、クラウドストレージ経由で集計されたパフォーマンスデータを取得します。 |
| Protect360の<Anchor target="_blank" href="/marketers/ja/docs/raw-data-export-page">ローデータ</Anchor>を取得します。 |

<div id="integration-validation-period" />

## 連携の審査期間

AppsFlyerのエコシステムの健全性を保ち、無効なトラフィックから内部システムを保護するため、すべての新規アドネットワーク連携には審査期間が設けられています。この期間中、AppsFlyerがトラフィックを詳しく検証し、品質を評価します。その後、<Anchor target="_blank" href="/marketers/ja/docs/partner-integrations">Partner Marketplace</Anchor>で、ほかの広告主も連携を利用できるようになります。トラフィックの品質基準を満たさないアドネットワーク連携は、削除の対象になります。

<div id="validation-periodfaq" />

### 審査期間に関するよくある質問

| **質問** | **回答** |
| --- | --- |
| <span id="why-cant-advertisers-find-me-on-the-marketplace"></span>連携を完了したのに、広告主がPartner Marketplaceで自社を見つけられないのはなぜですか？ | 審査期間中、自社の連携が表示されるのは、紹介元の広告主に限られます。トラフィックの品質が確認されると、すべての広告主が自社の連携を利用できるようになったことを知らせるメールが届きます。 |
| <span id="what-should-i-do-to-make-the-integration-available-for-all-advertiers"></span>連携の承認を得るために、何をすればよいですか？ | 紹介元の広告主に、十分な量の高品質なトラフィックを提供してください。 |
| <span id="when-should-i-expect-to-receive-the-validation-completion-email"></span>審査完了のメールはいつ届きますか？ | 審査に必要な量のトラフィックを確認できた時点で、審査期間の終了を知らせるメールが届きます。 |
| <span id="can-i-know-the-current-status-of-the-validation-period"></span>審査の現在の状況を確認できますか？ | 審査が終了し、通知メールが届いた時点で結果を確認できます。途中経過は確認できません。 |
| <span id="what-are-the-validation-criteria-based-on"></span>審査基準は何に基づいていますか？ | 審査基準は、<Anchor target="_blank" href="/marketers/ja/docs/protect360-anti-fraud-guide">Protect360</Anchor>の動的な機械学習アルゴリズムに基づいています。業界のベストプラクティスに加え、トラフィックの品質や量、データ全体の有効性などを総合的に考慮します。 |
| <span id="another-adviertiser-wants-to-work-with-me"></span>審査期間中に、別の広告主から連携したいと言われた場合はどうなりますか？ | 審査期間中、自社の連携が表示されるのは、紹介元の広告主に限られます。審査を通過し、審査期間が終了すると、ほかの広告主も自社との連携を利用できるようになります。 |
| <span id="my-integration-fails"></span>審査を通過できなかった場合、連携はどうなりますか？ | トラフィックの品質改善を確認するために審査期間が延長される場合と、AppsFlyerから連携が恒久的に削除される場合があります。いずれの場合も、結果が通知されます。 |

<div data-zendesk-anchors="what-is-appsflyer=appsflyer%E3%81%A8%E3%81%AF h_01J09255QNBFRV8DYZPGG990A0=appsflyer%E3%81%A8%E3%81%AF ad-network-onboarding=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AE%E5%88%A9%E7%94%A8%E9%96%8B%E5%A7%8B%E3%81%BE%E3%81%A7%E3%81%AE%E6%B5%81%E3%82%8C h_01J09255QN61VPW292PC2CH9KN=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AE%E5%88%A9%E7%94%A8%E9%96%8B%E5%A7%8B%E3%81%BE%E3%81%A7%E3%81%AE%E6%B5%81%E3%82%8C h_01J09255QNGD66T140ERW4WP8Z=if-you-need-help onboarding-steps=%E5%88%A9%E7%94%A8%E9%96%8B%E5%A7%8B%E3%81%AE%E6%89%8B%E9%A0%86 h_01J09255QNZ9QXXFB54YRYCM8P=%E5%88%A9%E7%94%A8%E9%96%8B%E5%A7%8B%E3%81%AE%E6%89%8B%E9%A0%86 part-1-integration-and-testing=%E3%83%91%E3%83%BC%E3%83%881--%E9%80%A3%E6%90%BA%E8%A8%AD%E5%AE%9A%E3%81%A8%E3%83%86%E3%82%B9%E3%83%88 h_01J09255QN35ZBKE2R2HDDZWSZ=%E3%83%91%E3%83%BC%E3%83%881--%E9%80%A3%E6%90%BA%E8%A8%AD%E5%AE%9A%E3%81%A8%E3%83%86%E3%82%B9%E3%83%88 h_01J0JS136CTYEF6F29H8R1NV29=authorized-agencies part-2-test-using-advertiser-apps=%E3%83%91%E3%83%BC%E3%83%882--%E5%BA%83%E5%91%8A%E4%B8%BB%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E3%82%92%E4%BD%BF%E3%81%A3%E3%81%9F%E3%83%86%E3%82%B9%E3%83%88 h_01J09255QP11XJD3C83VZZXXQZ=%E3%83%91%E3%83%BC%E3%83%882--%E5%BA%83%E5%91%8A%E4%B8%BB%E3%81%AE%E3%82%A2%E3%83%97%E3%83%AA%E3%82%92%E4%BD%BF%E3%81%A3%E3%81%9F%E3%83%86%E3%82%B9%E3%83%88 part-3-appsflyer-dashboard-and-reporting-options=%E3%83%91%E3%83%BC%E3%83%883--appsflyer%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%A8%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E6%A9%9F%E8%83%BD%E3%81%AE%E5%88%A9%E7%94%A8 h_01J09255QPSSD8CF0HR059RWXZ=%E3%83%91%E3%83%BC%E3%83%883--appsflyer%E7%AE%A1%E7%90%86%E7%94%BB%E9%9D%A2%E3%81%A8%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E6%A9%9F%E8%83%BD%E3%81%AE%E5%88%A9%E7%94%A8 integration-validation-period=%E9%80%A3%E6%90%BA%E3%81%AE%E5%AF%A9%E6%9F%BB%E6%9C%9F%E9%96%93 h_01J09255QP82ZYZDJMA74SRYGZ=%E9%80%A3%E6%90%BA%E3%81%AE%E5%AF%A9%E6%9F%BB%E6%9C%9F%E9%96%93 validation-period%E2%80%94faq=%E5%AF%A9%E6%9F%BB%E6%9C%9F%E9%96%93%E3%81%AB%E9%96%A2%E3%81%99%E3%82%8B%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F h_01J09255QP77BME57P9B7S222V=%E5%AF%A9%E6%9F%BB%E6%9C%9F%E9%96%93%E3%81%AB%E9%96%A2%E3%81%99%E3%82%8B%E3%82%88%E3%81%8F%E3%81%82%E3%82%8B%E8%B3%AA%E5%95%8F" />
