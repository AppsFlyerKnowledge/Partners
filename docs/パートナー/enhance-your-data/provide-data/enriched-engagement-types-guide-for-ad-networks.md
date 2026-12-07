---
title: アドネットワーク向けEnriched Engagement Typesガイド
metadata:
  keywords:
    - Advertisers
    - Partners
    - Marketers
    - Data Management
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-yael-sharabi
    - Marketers
    - Data Management
  created_at: '2024-10-15T10:54:29Z'
  edited_at: '2026-11-12T12:04:13Z'
  id: 29221265052433
  locale: ja
  section: Provide data
  section_id: 6551209900817
  url: https://support.appsflyer.com/hc/ja/articles/29221265052433
---
> **概要：** 広告に対するユーザーのさまざまな関わり方を反映し、キャンペーンを正確かつ効果的に最適化できるよう、Enriched Engagement Types（EET）のアトリビューションリンクを作成する方法を説明します。

Enriched Engagement Types（EET）は、広告が一瞬目に入る段階から直接的な反応に至るまで、広告を見たり操作したりするユーザーのさまざまな関わり方と、その意図を表します。本記事では、ユーザーが広告に対して行った操作に応じて、パートナーがアトリビューションリンクでどのエンゲージメントタイプをAppsFlyerに送信すべきかを説明します。

<div id="disclaimer" />

> ❗️ **注意**
>
> 本記事では、EETのうち、パートナーに関係する内容を説明します。 EETの概要と詳細は、<Anchor target="_blank" href="/marketers/ja/docs/about-enriched-engagement-types#which-ad-networks-report-enriched-engagement-types">Enriched Engagement Types</Anchor>の記事を参照してください。

<div id="which-networks-can-report-eet-to-appsflyer" />

## EETをAppsFlyerに送信できるアドネットワーク

AppsFlyerのパートナープログラムでPremier、Advance、Engageの基準を満たすアドネットワークが、Enriched Engagementを利用できます。これらのレベルは、共通の顧客に質の高いトラフィックを継続的かつ大規模に提供してきた十分な実績を持つアドネットワークを対象としています。また、透明性と信頼性の高い方法でエンゲージメントデータを送信し、AppsFlyerの幅広いサービスと連携していることも条件です。

<div id="note" />

> 📘 **注意**
>
> エンゲージビューとエンゲージクリックの送信を開始するには、AppsFlyerサポートにお問い合わせください。

[EETを送信できるアドネットワークの一覧](#01JCAT81K2EJNH91YS6NJGMXMB-data-title)を参照してください。

<div id="warning" />

> ❗️ **警告**
>
> 許可されていないアドネットワークから送信されたクリックやインプレッションに、`af_engagement_type`パラメータが含まれている場合、それらは拒否され、アトリビューションには使用されません。

<div id="engaged-click-or-engaged-view-attribution-flow" />

<Accordion title="エンゲージクリック・エンゲージビューによるアトリビューションの流れ">

広告の最初の表示から、エンゲージクリックまたはエンゲージビューを経由してインストールイベントのアトリビューション先が決まるまでの流れは、以下のとおりです。

1. アドネットワークが広告を表示します。
2. アドネットワークが、`af_ad_tran_id`を指定したインプレッションをAppsFlyerに送信します。
3. ユーザーが広告に対して操作などのエンゲージメントを行います。
4. アドネットワークが、`af_engagement_type`、`af_ad_tran_id`、`af_ad_format`、`af_ad_type`を含むクリックまたはインプレッションを送信します。任意で`viewability`パラメータも含められます。
5. AppsFlyerが、インストールイベントとエンゲージクリックまたはエンゲージビューを照合します。
6. AppsFlyerが、インストールイベントのアトリビューション先を当該アドネットワークと判定します。

</Accordion>

<div id="parameters-for-reporting-engagement-types-in-attribution-links" />

<Accordion title="アトリビューションリンクでエンゲージメントタイプを送信するためのパラメータ">

アドネットワークは、アトリビューションリンクに以下のパラメータを含めることで、エンゲージメントタイプを送信できます。

* `af_engagement_type`：エンゲージメントの種類。例：`engaged_click`、`click_to_app`、`engaged_view`。<Anchor target="_blank" href="/marketers/ja/docs/about-enriched-engagement-types#拡張エンゲージメントタイプとは">エンゲージメントタイプの一覧と各タイプの説明</Anchor>を参照してください。
* `af_ad_type`：広告の種類。例：`rewarded_video`、`interstitial`、`banner`。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#af_ad_type">広告タイプの一覧と各タイプの説明</Anchor>を参照してください。
* `af_ad_format`：広告のフォーマット。例：`text`、`image`、`video`、`playable`。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#af_ad_format">広告フォーマットの一覧と各フォーマットの説明</Anchor>を参照してください。
* `viewability`：エンゲージメントに関する追加情報（任意）。例：`af_video_total_length`、`af_ad_time_viewed`、`af_audio_played_length`。<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters#ビューアビリティのパラメータ">ビューアビリティに関する項目の一覧と説明</Anchor>を参照してください。
* `af_ad_tran_id`：エンゲージクリックやエンゲージビューを、それ以前のインプレッションと照合して検証するためのトランザクションID。
* `is_skoverlay=true`または`is_autostore=true`：[SKOverlay](https://developer.apple.com/documentation/storekit/skoverlay)またはAndroid Auto Inline Installsによって発生したエンゲージビューを識別します。

**エンゲージクリックの例**

```http HTTPS
https://app.appsflyer.com/com.greatapp?pid=greatnetwork_int&c=GreatCampaign&af_siteid=A1b1&af_engagement_type=engagegd_click&af_ad_type=interstitial&af_ad_format=playable&af_ad_tran_id=50b175dd-d804-4715-b415-0206f6c891e0
```

**エンゲージビューの例**

```http
https://impression.appsflyer.com/com.greatapp?pid=greatnetwork_int&c=GreatCampaign&af_siteid=A1b1&af_engagement_type=engagegd_view&af_ad_type=interstitial&af_ad_format=video&af_ad_tran_id=50b175dd-d804-4715-b415-0206f6c891e0&af_video_total_length=20&af_video_played_length=15
```

</Accordion>

<div id="user-engagements-to-report-as-engaged-clicks" />

<Accordion title="エンゲージクリックとして送信するユーザーの操作">

*エンゲージクリック*とは、アプリストアへのリダイレクトやアプリの起動を伴わず、広告に対する操作を続けるためのクリックです。

アドネットワークが`af_engagement_type=engaged_click`を指定して送信するユーザーの操作には、以下のようなものがあります。

* **プレイアブル広告：** 広告内のミニゲームやインタラクティブなコンテンツをタップするなど、広告を操作するためのクリック。
* **ソーシャルメディアでの反応：** 広告へのいいね、コメント、シェアなど、さらなる反応や拡散につながるクリック。
* **リダイレクト：** ランディングページや外部のコンテンツサイト・ページにアクセスするためのクリック。
* **ダイナミック商品広告・カタログ・カルーセル：** 商品を切り替えて閲覧するためのクリック。
* **ウィッシュリストへの追加：** 広告で紹介されている商品を、アプリや外部Webサイトのウィッシュリスト・お気に入りに追加するためのクリック。
* **後で見るための保存：** 広告やその内容を保存するクリック。広告を再度見たり、詳しく確認したりすることへの関心を示します。
* **ブックマーク・コレクションへの追加：** アプリ内で広告をブックマークしたり、コレクションに追加したりするクリック。広告を再度見る意図や、分類して保存する意図を示します。
* **広告のミュート解除：** 音声を有効にするためのクリック。

**エンゲージクリックとして送信しない操作**

以下は、エンゲージクリックとして**送信してはいけない**ユーザー操作の例です。`engaged_click`を指定しないでください。

* **広告を閉じる：** 「×」ボタンなどをクリックして広告を閉じる操作。広告へのさらなる関わりを望んでいないことを示します。
* **広告のスキップ**：専用のボタンで広告をスキップし、目的のコンテンツに直接進む操作。広告がユーザーの関心を引かなかった、または関連性が低かったことを示します。
* **広告の報告**：不快、誤解を招く、不適切などの理由で広告を報告するクリック。広告内容への不満を示します。
* **オプトアウト・登録解除**：今後同様の広告を受け取らないよう、オプトアウトや登録解除を行うクリック。その広告やカテゴリとの関わりを断つ意図を示します。
* **広告からの離脱：** 現在の広告体験を終了するリンクやボタンをクリックし、広告に関連する画面やランディングページから離れる操作。
* **広告のミュート：** 動画の音声を消す操作。

</Accordion>

<div id="user-engagements-to-report-as-engaged-views" />

<Accordion title="エンゲージビューとして送信するケース">

以下の場合、アドネットワークは`af_engagement_type=engaged_view`を指定して送信します。

* **スキップ可能な広告：** 動画広告にスキップの選択肢が表示された後も、ユーザーが5秒以上視聴した場合。アドネットワークが視聴秒数を計測できない場合は、以下の条件で送信します。
  * 20秒を超える動画では、2/4視聴（50%視聴の計測ピクセルが発火した時点）で`engaged_view`を送信します。
  * 20秒未満の動画では、最後まで視聴された時点（100%再生完了）で`engaged_view`を送信します。
  * `af_ad_format`には、`video`または`playable`を指定する必要があります。
* **リワード動画：** ユーザーがリワード動画を最後まで視聴した場合。 `af_ad_type`には、`rewarded_video`を指定する必要があります。
* **StoreKitで自動表示される広告：** StoreKitで表示される広告（[`SKOverlay`](https://developer.apple.com/documentation/storekit/skoverlay)または[`SKStore`](https://developer.apple.com/documentation/storekit/skstoreproductviewcontroller)）のクリックは、パブリッシャーではなく、AppleがSKAdNetwork（SKAN）のアトリビューションのために記録します。 Android Auto Inline Installs（autostore）でも同様です。

  アドネットワーク側では、ユーザーが広告に反応したかどうかを確認できません。そのため、実際にエンゲージメントがなくても、広告が表示されるたびにインプレッションまたはクリックを送信します。

  広告が表示されるたびに`click_to_app`を送信することもできますが、クリック率が極端に高くなるおそれがあります。 AndroidのAuto Inline Installsでも同様です。

  このリスクを抑えるため、代わりに`engaged_view`を送信することを推奨します。この場合、アトリビューションリンクには、iOSでは`is_skoverlay=true`、Androidでは`is_autostore=true`を含める必要があります。

**エンゲージビューとして送信しないケース**

以下は、エンゲージビューとして**送信してはいけない**ケースです。`engaged_view`ではなく、`view`を指定して送信してください。

* ユーザーがスキップ不可の広告を視聴し、その広告がリワード動画ではなく、`SKOverlay`や`autostore`広告も重ねて表示されていない場合。

</Accordion>

<div id="01JCAT81K2EJNH91YS6NJGMXMB-data-title" />

<Accordion title="EETを送信できるアドネットワーク">

許可リストには、エンゲージクリックとエンゲージビューを除くEETイベントを、AppsFlyerが処理できるパートナーが含まれています。このリストにあるアドネットワークが、エンゲージクリックとエンゲージビューの処理も希望する場合は、AppsFlyerサポートにお問い合わせください。すでにエンゲージクリックとエンゲージビューの処理に対応しているアドネットワークは、<Anchor target="_blank" href="/marketers/ja/docs/about-enriched-engagement-types#エンゲージビューとエンゲージクリックを報告できるアドネットワーク">広告主向けEETの記事</Anchor>を参照してください。

<div id="warning-1" />

> ❗️ **警告**
>
> 許可されていないアドネットワークから送信されたクリックやインプレッションに、`af_engagement_type`パラメータが含まれている場合、それらは拒否され、アトリビューションには使用されません。

| パートナー名 |
| --- |
| AdColony |
| Adaction |
| Adaction3 |
| Adikteev |
| adjoe GmbH |
| Amazon |
| Amazon DSP |
| AppLovin |
| Appier |
| Appnext |
| Apple Search Ads |
| Aura from Unity |
| AWIN |
| Bidease |
| ByteDance Ads China |
| Cauly |
| Criteo |
| Digital Turbine |
| Digital Turbine On Device |
| Fluent |
| Glance |
| Google Ads (Adwords) |
| Google Marketing Platform (DV360/CM360) |
| Hotstar |
| Huawei |
| InMobi DSP |
| ironSource |
| Jampp |
| Josh |
| Kakao |
| Kuaishou |
| Liftoff |
| Line |
| Meta ads |
| Mintegral |
| Mistplay |
| Motorola Pre-Install |
| Naver |
| OPPO |
| OPPO Global |
| OPPO Store Traffic(Global) |
| OPPOPAI Pre-Install |
| PayTM |
| Rakuten |
| Reddit |
| Remerge |
| RevX |
| Samsung |
| Smadex |
| Snapchat |
| Stackadapt |
| Tapjoy |
| Tencent AMS |
| TikTok For Business - Advanced SRN |
| TikTok for Business - Legacy |
| The Trade Desk |
| Transsion |
| Treasure Data |
| Truecaller |
| Unity Ads |
| Vivo Preload |
| vivo Global |
| Vungle |
| X Ads (formerly Twitter Ads) |
| Xiaomi Global |
| XiaomiPAI Pre-Install |
| Yahoo Japan |
| Yandex |
| YouAppi |

</Accordion>

<div data-zendesk-anchors="01JA7WZH43ECDKRC0R0J89ED1E=%E6%B3%A8%E6%84%8F which-networks-can-report-eet-to-appsflyer=eet%E3%82%92appsflyer%E3%81%AB%E9%80%81%E4%BF%A1%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF h_01JJPVYGWZSFSATZ4TH5VBSVXW=eet%E3%82%92appsflyer%E3%81%AB%E9%80%81%E4%BF%A1%E3%81%A7%E3%81%8D%E3%82%8B%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF 01JAN5JRM56C6S6EP27WFJ2Y4W=%E6%B3%A8%E6%84%8F-1 h_01J00XFV133YYAB7YPQNXM5R37=%E8%AD%A6%E5%91%8A 01JA7WZH46RJBG996NG9EZV7T9=engaged-click-or-engaged-view-attribution-flow 01JA7WZH4BZVGS9Z1NNHQC72N6=parameters-for-reporting-engagement-types-in-attribution-links 01JA7WZH4JDJFCVT25WJ4GNE20=user-engagements-to-report-as-engaged-clicks 01JA7WZH4Q32TEWM5EKME142R7=user-engagements-to-report-as-engaged-views 01JCAT81K2EJNH91YS6NJGMXMB%20data-title%3D=01JCAT81K2EJNH91YS6NJGMXMB-data-title allowed-network-list=01JCAT81K2EJNH91YS6NJGMXMB-data-title h_01JJPVYGWZ4T6TPFRWTR2AB027=%E8%AD%A6%E5%91%8A-1" />
