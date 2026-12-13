---
title: Metaキャンペーン管理パートナーとAppsFlyerの連携
metadata:
  keywords:
    - Callbacks
    - Integration
    - Facebook
    - Partner
    - In-App
    - partner account
    - User Level
    - Data policy
    - FMP
    - Partners
    - Developers
    - Marketers
    - Mobile Attribution
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-ravid-naori
    - Marketers
    - Mobile Attribution
  created_at: '2015-03-29T12:38:26Z'
  edited_at: '2026-11-12T12:07:50Z'
  id: 207034146
  locale: ja
  section: Marketing partner onboarding
  section_id: 6551118224657
  url: https://support.appsflyer.com/hc/ja/articles/207034146
---
> **概要：** Metaキャンペーン管理パートナーがAppsFlyerから受信できるデータの種類を紹介します。

<div id="install-postbacks" />

## インストールポストバック

コンバージョンが発生すると、AppsFlyerは以下のパラメータを返すことができます。

| パラメータ名 | マクロ表記 |
| --- | --- |
| キャンペーン名 | `{campaign_name}` |
| キャンペーンID | `{campaign_id}` |
| 広告セット名 | `{adset_name}` |
| 広告セットID | `{adset_id}` |
| 広告グループ名 | `{adgroup_name}` |
| 広告グループID | `{adgroup_id}` |
| イベント発生時刻（切り上げ） | `{timestamp}` |
| 一意のAppsFlyerユーザーID | `{sha1-appsflyer-device-id}` |
| MD5でハッシュ化したデバイスID | `{md5IDFA\md4GAID}` |
| ビュースルーによるアトリビューションかどうか | `{is-impression}` |
| チャネル（Instagram、Meta Audience Network、Facebook、Messenger） | `{af_channel}` |
| 国・地域 | `{user_country}` |

<div id="example" />

> 📄 **例**
>
> http://mcmp_postbackURL.........&mcmp_ADset_name =`{adset_name}`

<div id="in-app-event-postbacks" />

## アプリ内イベントポストバック

アプリ内イベントが発生すると、AppsFlyerは上記に加えて以下のパラメータを返すことができます。

| パラメータ名 | マクロ表記 |
| --- | --- |
| イベント名* | `{event_name}` |
| イベント値 | `{event_value}` |

<div id="example-1" />

> 📄 **例**
>
> `http://FMP_postbackURL.........&eventname={event_name}`

* Metaキャンペーン管理パートナーは、広告主がAppsFlyer SDKで設定したアプリ内イベント名をそのまま受信するか、広告主がイベントごとの自由入力欄に入力した名前を受信するかを選択できます。

<div id="user-level-data-policy" />

## ユーザーレベルデータの取り扱い方針

* AppsFlyerは、IDFAやAndroid ID / 広告IDを送信できません。

* AppsFlyerは、インストールやイベントのタイムスタンプを1時間単位で切り上げて送信します。

たとえば、インストールが16時32分42秒に発生した場合、タイムスタンプとして17時を送信できます。

* AppsFlyerは、独自に生成したランダムIDをイベントに付与できます。このIDは、IDFAやAndroid IDを基に生成したものではなく、Meta広告専用のIDである必要があります。アプリ内イベントのポストバックでも、同じランダムIDを送信できます。

<div id="note" />

> 📘 **注意**
>
> Metaの規約に基づき、ポストバックを受信できるのは、Ad Technologyバッジを取得している企業に限られます。

<div id="example-2" />

> 📄 **例**
>
> <Image align="center" alt="" src="https://files.readme.io/6832879dafaadb91a795988abdc5e51203c9c1775054e35829cfe60cb2175a66-360001440909.png" />
>
> Metaキャンペーン管理パートナーの一覧は、<Anchor target="_blank" href="https://www.facebook.com/business/partner-directory/search?programBadges=ADTECH_FB.ADTECH_IG&solution_type=campaign_management">こちら</Anchor>をご覧ください。

<div data-zendesk-anchors="install-postbacks=%E3%82%A4%E3%83%B3%E3%82%B9%E3%83%88%E3%83%BC%E3%83%AB%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF inapp-event-postbacks=%E3%82%A2%E3%83%97%E3%83%AA%E5%86%85%E3%82%A4%E3%83%99%E3%83%B3%E3%83%88%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF userlevel-data-policy=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%83%AC%E3%83%99%E3%83%AB%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E5%8F%96%E3%82%8A%E6%89%B1%E3%81%84%E6%96%B9%E9%87%9D" />
