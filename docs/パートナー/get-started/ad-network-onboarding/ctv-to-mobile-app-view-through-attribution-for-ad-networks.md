---
title: アドネットワーク向け ｜ CTV広告によるモバイルアプリのビュースルーアトリビューション
metadata:
  keywords:
    - Attribution
    - Ad Networks
    - Partners
    - CTV
    - CTV Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-roi-tamir
    - CTV Attribution
    - Ad Networks
  created_at: '2022-08-21T06:49:24Z'
  edited_at: '2026-11-12T12:07:00Z'
  id: 8528418936977
  locale: ja
  section: Ad network onboarding
  section_id: 6551058566033
  url: https://support.appsflyer.com/hc/ja/articles/8528418936977
---
> **At a glance:** コネクテッドTV（CTV）デバイスで視聴された広告に、モバイルアプリのインストールをアトリビューションします。

<div id="ctv-to-mobile-app-attribution-for-ad-networks" />

## アドネットワーク向けCTV広告からモバイルアプリへのアトリビューション

AppsFlyerのクロスプラットフォーム用インプレッションURLを使うと、モバイルアプリのインストールをCTV上で表示された広告にアトリビューションできます。同じ世帯内での複数のインストールを、同一のCTV広告インプレッションにアトリビューションできます。

<Image align="center" alt="CTV広告からモバイルアプリへのアトリビューションの流れ" src="https://files.readme.io/401bcb083e1cc618794cb302668f7271cf825a5a6045ff10055e0164baf423a1-19774176963473.jpg" />

CTV-to-mobileアプリのビュースルーアトリビューションには、<Anchor target="_blank" href="/marketers/ja/docs/set-up-cross-platform-links-for-multi-device-campaigns#setup">OneLinkインプレッションURL</Anchor>を使用します。このURLは、広告主が作成したクロスプラットフォーム用OneLinkテンプレート（テンプレートID付き）に基づくものです。これにより、AndroidアプリとiOSアプリなど、異なるプラットフォームの複数のアプリを1つのURLにまとめられます。

ユーザーがCTV上で広告を視聴した際に、インプレッションURLをリアルタイムでAppsFlyerに送信してください。 

URLの例：

```
https://impressions.onelink.me/{template_id}?pid=__media_source__&af_xplatform=true&af_xplatform_vt_lookback=24h&af_siteid=__CSITE__&c=__CAMPAIGN_NAME__&af_channel=__PLACEMENT__&af_c_id=__CAMPAIGN_ID__&af_adset=__AID_NAME__&af_adset_id=__AID__&af_ad=__CID_NAME__&af_ad_id=__CID__&af_source_platform=__source_platform__&af_source_device_category=__device_category__&af_ad_type=__CTYPE__&af_ip=__IP__&af_ua=__UA__&redirect=false
```

コンバージョンが発生するたびに、AppsFlyerから自社にポストバックが送信されます。

> 📘 **Note**
>
> この機能は、指定されたパートナーのみ利用できます。利用を希望する場合は、担当のPartner Development Manager（PDM）にお問い合わせください。

<Accordion title="CTV-to-mobileアトリビューションの設定">

**広告主とのCTV-to-mobileアプリのビュースルーアトリビューションを設定するには**、次の手順を実行します。

1. <Anchor target="_blank" href="/partners/ja/docs/getting-started-onboarding-guide-for-ad-networks">AppsFlyerの連携済みパートナー</Anchor>であり、ポストバックが正しく設定され、AppsFlyerとの[CTV-to-mobileアプリの連携テスト](/docs/ctv-to-mobile-app-view-through-attribution-for-ad-networks#test-partner-integration)が完了していることを確認します。
2. URLに[必須パラメータ](/docs/ctv-to-mobile-app-view-through-attribution-for-ad-networks#parameters)と、必要な追加パラメータが含まれていることを確認します。
3. ユーザーのIPアドレスとユーザーエージェントをAppsFlyerに送信します。これらは、CTV-to-mobileアプリのビュースルーアトリビューションに必須です。以下のいずれかの方法で送信できます。
   1. インプレッションURLの`af_ip`パラメータと`af_ua`パラメータで送信します。
   2. リクエストヘッダー内の`<X-Forwarded-For>`と`<User-Agent>`で送信します。

</Accordion>

<Accordion title="パートナー連携のテスト">

**CTV-to-mobileアプリのビュースルーアトリビューションをテストするには**、次の手順を実行します。

1. 以下のテストアプリを使用します。com.appsflyer.android.deviceid、id1192323960
2. AppsFlyerのPartner Solutionsチームに連絡し、テスト用URLを入手します。連絡するには、<Anchor target="_blank" href="https://hq1.appsflyer.com/auth/login">パートナー管理画面</Anchor>にログインし、上部メニューで<strong>［Help（ヘルプ）］</strong> > <strong>［Contact our team（担当チームに問い合わせ）］</strong>をクリックします。
   * サンプルURL：`https://impressions.onelink.me/dfHa?pid=partner_int&c=test_1&af_xplatform=true&af_xplatform_vt_lookback=24h&af_ip=MACRO&af_ua=MACRO&redirect=false`
3. `pid`パラメータに指定されているパートナーIDが正しいことを確認します。
4. `af_ip`パラメータに自社のテスト環境のIPアドレスを入力します。
5. `af_ua`パラメータに自社のテスト環境のユーザーエージェントを入力します。
6. デスクトップのブラウザーにURLを入力します。
7. モバイルデバイスでアプリストアを開き、アプリをダウンロードしてインストールし、起動します。
8. AppsFlyerに新しいインストールが表示され、対応するポストバックも送信されます。インストールが表示されない場合や、ポストバックを受信できない場合は、Partner Solutionsチームにお問い合わせください。

</Accordion>

<Accordion title="パラメータ">

以下のパラメータは、広告主へのアトリビューションデータの提供と計測に使用します。

| パラメータ | 必須 | 説明 |
| --- | --- | --- |
| template\_id | ✓ | <Anchor target="_blank" href="/marketers/ja/docs/create-a-onelink-template">OneLinkテンプレート</Anchor>のID。テンプレートには広告主のアプリの基本的なリダイレクト設定が含まれ、ほかのリンクを作成する際の基になります。注意：`template_id`の値はエンコードしないでください。 |
| pid | ✓ | 広告を配信するメディアソース（アドネットワーク）に、AppsFlyerが割り当てたパートナー識別子。 |
| af\_xplatform | ✓ | <ul><li>広告主が設定し、リンクがクロスプラットフォームアトリビューションに対応しているかどうかを示します。</li><li>値：true / false</li></ul> |
| af\_xplatform\_vt\_lookback | - | インプレッション発生後、アプリのインストールをそのインプレッションにアトリビューションできる期間を、時間単位で設定します。指定できる値：1h～72h（時間）。デフォルトは24hです。 |
| af\_ip | ✓ | <ul><li>広告を表示するCTVデバイスのIPアドレス。</li><li>IPアドレスをURLで送信しない場合は、必ずリクエストヘッダーで送信してください。CTV-to-mobileアプリのアトリビューションに必要です。</li></ul> |
| af\_ua | ✓ | <ul><li>広告を表示するCTVデバイスのユーザーエージェント。</li><li>ユーザーエージェントをURLで送信しない場合は、必ずリクエストヘッダーで送信してください。CTV-to-mobileアプリのアトリビューションに必要です。</li></ul> |
| af\_source\_platform | - | <ul><li>インプレッションが発生したデバイスのOSを示す、あらかじめ定められた値。</li><li>値：<ul><li>android</li><li>ios</li><li>tizen</li><li>webos</li><li>smartcast</li><li>roku</li><li>windowsphone</li><li>vidaa</li><li>PlayStation</li><li>website</li></ul></li></ul> |
| af\_source\_device\_category | - | <ul><li>インプレッションが発生したデバイスの種類を示す、あらかじめ定められた値。<ul><li>tv</li><li>mobile\_phone</li><li>desktop</li><li>tablet</li><li>set\_top\_box</li><li>games\_console</li><li>unknown\_device\_category</li><li>media\_player</li></ul></li></ul> |

URLに追加できるその他のパラメータについては、<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">アトリビューションリンクの構造とパラメータの記事</Anchor>を参照してください。

</Accordion>

<Accordion title="仕様と制限事項">

| 項目 | 説明 |
| --- | --- |
| アトリビューション期間 | ルックバック期間のパラメータ`af_xplatform_vt_lookback`に応じて、1～72時間。 |
| リターゲティング | <ul><li>リアトリビューション：クロスプラットフォームからモバイルへのアトリビューションで対応。その他のプラットフォームでは未対応。</li><li>リエンゲージメント：未対応</li></ul> |
| アトリビューション方法 | 確率的モデリング（IPアドレス）を用いたビュースルーアトリビューション |
| 世帯単位のアトリビューション | 対応。同じ世帯内での複数のインストールを、同一のCTV広告インプレッションにアトリビューションできます。 |
| パートナー連携のテスト | モバイルアプリ間の不正率が高いと判定されたアドネットワーク、または同様の判定を受けた別のメディアソースと関係のあるアドネットワークは利用できません。 |

</Accordion>

<div data-zendesk-anchors="ctvtomobile-app-attribution-for-ad-networks=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91ctv%E5%BA%83%E5%91%8A%E3%81%8B%E3%82%89%E3%83%A2%E3%83%90%E3%82%A4%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E3%81%B8%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3 h_01HE2X91GTDTPKKFBRRYYFMHDW=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E5%90%91%E3%81%91ctv%E5%BA%83%E5%91%8A%E3%81%8B%E3%82%89%E3%83%A2%E3%83%90%E3%82%A4%E3%83%AB%E3%82%A2%E3%83%97%E3%83%AA%E3%81%B8%E3%81%AE%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3" />
