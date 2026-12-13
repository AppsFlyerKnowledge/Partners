---
title: アドネットワーク・代理店向け検証ルール
metadata:
  keywords:
    - Agency
    - Networks
    - Validation Rules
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
  created_at: '2017-09-18T13:53:49Z'
  edited_at: '2026-11-12T12:02:08Z'
  id: 115004751486
  locale: ja
  section: Rejected traffic
  section_id: 6551666000273
  url: https://support.appsflyer.com/hc/ja/articles/115004751486
---
> **概要：** 広告主は検証ルールを使用して、条件に合わないインストールやアプリ内イベント（IAE）について、インストール自体、アトリビューション、アプリ内イベントをブロックする条件を手動で設定できます。連携済みパートナー（アドネットワークや代理店）は、ルールを確認し、ブロックされたインストール、アトリビューション、アプリ内イベントのレポートを取得できます。

<div id="about-validation-rules" />

## 検証ルールについて

検証ルールには、以下の特徴があります。

* 広告主がルール作成画面で条件とロジックを設定し、アプリのインストールやアプリ内イベントを、受け入れるものとブロックするものに振り分けます。
* さまざまなパラメータに基づいて条件を設定でき、以下のようなケースに対応します。
  * キャンペーンのターゲット条件に合わないインストール（対象外の地域やOSバージョンなど）。
  * 広告主とパートナーの間で交わした広告発注書の条件を満たさないインストール。
  * 不正なパブリッシャーやマルウェアなどによるインストールハイジャック。
  * ボット、エミュレーター、デバイスファームから送信される偽のインストールやアプリ内イベント。
* アプリ内イベント用に設定したルールは、インストールがまだブロックされていないユーザーのアプリ内イベントにのみ適用されます。
* 特定のアドネットワークを対象に含むルールは、そのアドネットワークの担当者が閲覧できます。ただし、同じルールに含まれるほかのアドネットワークは確認できません。
* リアルタイムで実行され、即座に処理が行われます。拒否ポストバックを設定しているパートナーには、拒否ポストバックが送信されます。<Anchor target="_blank" href="/partners/ja/docs/rejected-attribution-postbacks-to-integrated-partners">詳細はこちら</Anchor>。
* <Anchor target="_blank" href="/marketers/ja/docs/protect360-anti-fraud-guide">Protect360</Anchor>を契約している顧客は、Protect360による不正の自動ブロック・検出に加え、追加の条件も利用できます。 これらの条件は、インストールハイジャック、偽のインストール、偽のアプリ内イベントなど、さまざまな不正の検出に役立ちます。

<div id="availability-to-ad-networks-and-agencies" />

## アドネットワークと代理店が利用できる範囲

アドネットワークと代理店の検証ルールへのアクセスには、以下の条件が適用されます。

* 連携済みパートナーは、自社に適用される検証ルールの一覧を確認できます。
  * 同じルールにほかのパートナーが含まれていることは分かりますが、そのパートナー名は表示されません。
  * 検証ルールが複数のアプリに適用されていても、パートナーがその一部のアプリとしか連携していない場合は、連携しているアプリと、そのアプリに適用されるルールのみを確認できます。
* ルールをクリックして詳細を確認するには、広告主から<strong>［検証ルールの表示］</strong>権限を付与してもらう必要があります。
  * この権限は、デフォルトでは無効です。
  * 無効の場合、パートナーは<strong>［アクセス権限をリクエスト］</strong>をクリックできます。広告主に、アクセス権限のリクエストが通知されます。
* アドネットワークは、ルールを作成・編集できません。

<div id="agencies" />

### 代理店

代理店は、さらに以下の条件で検証ルールを利用できます。

* 広告主から<strong>［検証ルールの追加］</strong>権限を付与されている代理店は、ルールを作成・編集・削除できます。
  * ただし、編集・削除できるのは代理店自身が作成したルールのみで、広告主が作成したルールは編集・削除できません。
* Protect360の条件を含むルールを追加するには、以下が必要です。
  * 広告主がProtect360を契約していること。
  * 広告主から<strong>［Protect360ダッシュボードとローデータへのアクセス］</strong>権限を付与されていること。
* 代理店が連携中の複数アプリを対象とするルールを作成した後、広告主が一部のアプリとの連携を解除すると、ルールはアプリごとの個別のルールに分割されます。連携が解除されたアプリのルールは無効になります。

**検証ルールを開く手順**：

1. AppsFlyerのサイドメニューから、**［設定］** > <strong>［検証ルール］</strong>を選択します。
2. 検証ルールを確認するには、**アプリ所有者のアカウント**を選択します。
   * そのアプリ所有者のアカウントで設定されたルールのうち、自社からのトラフィックに適用されるルールの一覧が表示されます。
   * ルールセットの仕組みについては、<Anchor target="_blank" href="/marketers/ja/docs/implement-validation-rules-to-prevent-fraud">アプリ所有者向け検証ルール</Anchor>を参照してください。

<div id="reports" />

## レポート

<div id="protect360-fraud-export-data" />

### Protect360の不正データのエクスポート

広告主は、パートナー（アドネットワークや代理店）に<Anchor target="_blank" href="/marketers/ja/docs/raw-data-reporting-overview#protect360-fraud-and-validation-rules">権限</Anchor>を付与し、**［レポート］** > <strong>［データのエクスポート］</strong>から以下のレポートをダウンロードできるように設定できます。

* インストール：インストール自体がブロックされたもの、またはアトリビューションがブロックされたインストール。
* ブロックされたアプリ内イベント：拒否されたアプリ内イベント。広告主がProtect360を契約している必要があります。
* ブロックされたインストールのポストバック：パートナーにリアルタイムで送信された拒否ポストバックを、1つにまとめたレポート。

レポートの<strong>［ブロック理由］</strong>フィールドと<strong>［ブロック理由の値］</strong>フィールドには、値が入力されます。<strong>［ブロック理由の値］</strong>には、拒否の原因となったルール名が含まれます。

<div id="validation-rules-rejected-installation-postbacks" />

## 検証ルールによって拒否されたインストールのポストバック

AppsFlyerの連携済みパートナーは、ルールの適用によってインストールが拒否されるたびに、リアルタイムで<Anchor target="_blank" href="/partners/ja/docs/rejected-attribution-postbacks-to-integrated-partners">ブロックされたインストールのポストバックを受信</Anchor>できます。

詳細は、Partner Developmentの担当者にお問い合わせください。

<div data-zendesk-anchors="about-validation-rules=%E6%A4%9C%E8%A8%BC%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01HKA04414ZAS0EZX6AGHVTZHY=%E6%A4%9C%E8%A8%BC%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 availability-to-ad-networks-and-agencies=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%A8%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%8C%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E7%AF%84%E5%9B%B2 h_01HKA04415K37N997EDS8X26PK=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%A8%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%8C%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E7%AF%84%E5%9B%B2 agencies=%E4%BB%A3%E7%90%86%E5%BA%97 h_01HKA044155S4Y7DAGP05S5FJA=%E4%BB%A3%E7%90%86%E5%BA%97 reports=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HKA04415P5K6J4VXS64GA2SP=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 protect360-fraud-export-data=protect360%E3%81%AE%E4%B8%8D%E6%AD%A3%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E3%82%A8%E3%82%AF%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%88 h_01HKA0441501DKTQHT3X0G0RC7=protect360%E3%81%AE%E4%B8%8D%E6%AD%A3%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E3%82%A8%E3%82%AF%E3%82%B9%E3%83%9D%E3%83%BC%E3%83%88 validation-rules-rejected-installation-postbacks=%E6%A4%9C%E8%A8%BC%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AB%E3%82%88%E3%81%A3%E3%81%A6%E6%8B%92%E5%90%A6%E3%81%95%E3%82%8C%E3%81%9F%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF h_01HKA04415BR5XJABRHSWYTTS7=%E6%A4%9C%E8%A8%BC%E3%83%AB%E3%83%BC%E3%83%AB%E3%81%AB%E3%82%88%E3%81%A3%E3%81%A6%E6%8B%92%E5%90%A6%E3%81%95%E3%82%8C%E3%81%9F%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%81%AE%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF" />
