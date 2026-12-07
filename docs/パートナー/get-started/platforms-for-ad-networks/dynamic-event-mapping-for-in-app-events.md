---
title: アプリ内イベントの動的イベントマッピング
metadata:
  keywords:
    - In-App
    - Mapping
    - Dynamic Event Mapping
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
  created_at: '2016-05-26T08:48:23Z'
  edited_at: '2026-11-12T12:08:00Z'
  id: 208996726
  locale: ja
  section: Platforms for ad networks
  section_id: 6551055575185
  url: https://support.appsflyer.com/hc/ja/articles/208996726
---
> **概要：** ゴールIDに応じて、1つのアプリ内イベントに対して異なるポストバックをパートナー（TUNEやCAKEなど）が受信できるよう、アトリビューションリンクを設定します。

<div id="introduction" />

## はじめに

アプリ内イベントに対して、ゴールIDに応じて異なるポストバックを送信できます。

この機能は、HasOffersやCAKEを利用するネットワークのほか、SDKの1つのアプリ内イベントに対して異なるポストバックを受信したいネットワークに対応しています。

広告主は、管理画面の［連携済みパートナー］ページで、SDKの各イベントを、パートナーごとに使用する動的なイベントタグにマッピングします。このイベントタグは、通常のアプリ内イベントポストバックと、ブロックされたアプリ内イベントのポストバックの両方で使用されます。

これにより、アドネットワークは複数のキャンペーンを作成し、キャンペーンごとに別の動的イベントタグを設定できます（HasOffersではgoal\_idと呼ばれます）。動的イベントタグは、クリックURLに設定された値に基づいて、ポストバックでアドネットワークに渡されます。

<div id="attribution-link" />

## アトリビューションリンク

<div id="attribution-link-example" />

> 📄 **アトリビューションリンクの例**
>
> ：
>
> ```http
> https://app.appsflyer.com/com.xyz.abc?pid=mediasource_int&clickid={transaction_id}
> &goalid_1={XXX}&goalid_2={YYY}
> ```

広告主は、ネットワークの指示に従い、アプリ内イベントのセクションで、すべてのgoal\_idsをマッピングする必要があります（下図参照）。

以下の例では、level20\_finishedを$$click(goalid\_1)に、level25\_finishedを$$click(goalid\_2)にマッピングしています。

アプリのユーザーがレベル20を完了すると、AppsFlyerは該当する値（上記のアトリビューションリンクのXXX）を参照し、ポストバックで送信します。

その後、同じユーザーまたは別のユーザーがレベル25を完了すると、AppsFlyerは再びアトリビューションリンクを参照し、該当する値（この例ではYYY）をgoal\_idに動的に設定して、ポストバックで送信します。

<Image align="center" alt="Goadid.png" src="https://files.readme.io/35390305a93cc7a49f193fa1667b491827736252a9133bc01d01c07dfdc38586-360001400478.png" />

<div data-zendesk-anchors="introduction=%E3%81%AF%E3%81%98%E3%82%81%E3%81%AB attribution-link=%E3%82%A2%E3%83%88%E3%83%AA%E3%83%93%E3%83%A5%E3%83%BC%E3%82%B7%E3%83%A7%E3%83%B3%E3%83%AA%E3%83%B3%E3%82%AF" />
