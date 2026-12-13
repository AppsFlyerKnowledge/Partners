---
title: ユーザーをアプリストアにリダイレクトする方法
metadata:
  keywords:
    - clicks
    - Ad Networks
    - Partners
    - Data Management
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-yael-sharabi
    - Ad Networks
    - Data Management
  created_at: '2018-04-30T08:08:25Z'
  edited_at: '2026-11-12T12:04:16Z'
  id: 360000807629
  locale: ja
  section: Provide data
  section_id: 6551209900817
  url: https://support.appsflyer.com/hc/ja/articles/360000807629
---
> **概要：** 広告配信後にユーザーをアプリストアへリダイレクトする方法と、エンゲージメントデータをAppsFlyerに送信する方法を説明します。

<div id="overview" />

## 概要

AppsFlyerは、以下のような方法で、アトリビューションに使用するエンゲージメントデータ（クリックとインプレッション）を受け取ります。

* ユーザーが広告を**クリック**すると、[AppsFlyerを経由](#appsflyer経由でのリダイレクト)してアプリストアにリダイレクトされます。
* ユーザーが広告を**クリックまたは閲覧**すると、[アプリストアへ直接移動](#アドネットワークによるアプリストアへの直接誘導)します。その際、**サーバーからAppsFlyerにアトリビューションリンクが送信されます**。

どちらの場合も、通常の<Anchor target="_blank" href="/marketers/ja/docs/about-link-structure-and-parameters">アトリビューションリンクの構成とパラメータ</Anchor>を使用します。

<div id="note" />

> 📘 **注意**
>
> SRNの場合、専用のAPIでデータを受信します。

<div id="users-redirected-via-appsflyer" />

## AppsFlyer経由でのリダイレクト

広告がクリックされると、ユーザーはAppsFlyerに移動し、以下の流れでアプリストアにリダイレクトされます。

1. ユーザーがAppsFlyerにリダイレクトされます。
2. AppsFlyerがクリックを記録します。
3. AppsFlyerがユーザーをアプリストアにリダイレクトします。
4. ユーザーがアプリをインストールします。
5. AppsFlyerがインストールのアトリビューション先を判定します。

<div id="users-sent-directly-by-the-ad-network" />

## アドネットワークによるアプリストアへの直接誘導

広告がクリックされると、アドネットワークがユーザーをアプリストアに直接誘導し、リダイレクトの回数を最小限に抑えます。

1. ユーザーがアプリストアに移動します。
2. アドネットワークが、デバイスからAppsFlyerにエンゲージメントデータを送信します。
3. ユーザーがアプリをインストールします。
4. AppsFlyerがインストールのアトリビューション先を判定します。

<div id="sending-engagement-data-to-appsflyer" />

### AppsFlyerへのエンゲージメントデータの送信

ユーザーをアプリストアに直接誘導すると、リダイレクトの回数が減り、ユーザー体験が向上します。また、インストールを正確にアトリビューションでき、質の高いトラフィックの獲得につながります。

アドネットワークがAppsFlyerにクリックとインプレッションを送信できるのは、**ユーザーのデバイスから直接送信する場合のみ**です。

<div id="timing-of-sending-redirects" />

#### リダイレクトに伴うデータの送信タイミング

アドネットワークのアトリビューションや収益の取りこぼしを防ぐため、クリックとインプレッションはリアルタイムでAppsFlyerに送信する必要があります。

* **インプレッションURL**は、広告が配信された時点で送信します。
* **クリックURL**は、ユーザーが広告をクリックした時点で送信します。

<div data-zendesk-anchors="overview=%E6%A6%82%E8%A6%81 h_01HDY3CARC0A9504XGMJHYHGY4=%E6%A6%82%E8%A6%81 h_01HDY3CARCZK06C5XHEQFQYA8W=%E6%B3%A8%E6%84%8F redirect-users-via-appsflyer=appsflyer%E7%B5%8C%E7%94%B1%E3%81%A7%E3%81%AE%E3%83%AA%E3%83%80%E3%82%A4%E3%83%AC%E3%82%AF%E3%83%88 01HDYFGYW3FDR64C54KKPXRHDF=appsflyer%E7%B5%8C%E7%94%B1%E3%81%A7%E3%81%AE%E3%83%AA%E3%83%80%E3%82%A4%E3%83%AC%E3%82%AF%E3%83%88 send-users-directly-by-the-ad-network=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AB%E3%82%88%E3%82%8B%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B9%E3%83%88%E3%82%A2%E3%81%B8%E3%81%AE%E7%9B%B4%E6%8E%A5%E8%AA%98%E5%B0%8E 01HDYFH8ZCSP2SN4ZYQQVG7EED=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AB%E3%82%88%E3%82%8B%E3%82%A2%E3%83%97%E3%83%AA%E3%82%B9%E3%83%88%E3%82%A2%E3%81%B8%E3%81%AE%E7%9B%B4%E6%8E%A5%E8%AA%98%E5%B0%8E send-engagement-data-to-appsflyer=appsflyer%E3%81%B8%E3%81%AE%E3%82%A8%E3%83%B3%E3%82%B2%E3%83%BC%E3%82%B8%E3%83%A1%E3%83%B3%E3%83%88%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E9%80%81%E4%BF%A1 h_01HDYGSEFHVF8ZD43XCVNGYT9N=appsflyer%E3%81%B8%E3%81%AE%E3%82%A8%E3%83%B3%E3%82%B2%E3%83%BC%E3%82%B8%E3%83%A1%E3%83%B3%E3%83%88%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E9%80%81%E4%BF%A1 timing-of-sending-redirects=%E3%83%AA%E3%83%80%E3%82%A4%E3%83%AC%E3%82%AF%E3%83%88%E3%81%AB%E4%BC%B4%E3%81%86%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E9%80%81%E4%BF%A1%E3%82%BF%E3%82%A4%E3%83%9F%E3%83%B3%E3%82%B0 h_01HDXXDDXDEP43YHE3GF81BSKV=%E3%83%AA%E3%83%80%E3%82%A4%E3%83%AC%E3%82%AF%E3%83%88%E3%81%AB%E4%BC%B4%E3%81%86%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E9%80%81%E4%BF%A1%E3%82%BF%E3%82%A4%E3%83%9F%E3%83%B3%E3%82%B0" />
