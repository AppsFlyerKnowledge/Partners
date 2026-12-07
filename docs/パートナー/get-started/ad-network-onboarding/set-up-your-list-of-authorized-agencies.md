---
title: 承認済み代理店リストの設定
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
  created_at: '2024-06-09T19:29:56Z'
  edited_at: '2026-11-12T12:07:15Z'
  id: 25774607860113
  locale: ja
  section: Ad network onboarding
  section_id: 6551058566033
  url: https://support.appsflyer.com/hc/ja/articles/25774607860113
---
> **概要：** 自社のネットワーク連携を使ったキャンペーン運用を承認する代理店を管理します。

<div id="overview" />

## 概要

自社ネットワークの不正利用を防ぐため、自社のネットワーク連携を使ってキャンペーンを運用するすべての代理店は、事前の承認が必要です。代理店ID（`af_prt`）を承認済み代理店リストに追加して承認します。リストにない代理店は、パートナー設定画面がグレー表示になり、連携を設定できません。そのため、キャンペーンを管理できません。リストに追加した代理店への承認はアカウント全体に適用され、自社ネットワーク上のすべてのアプリでキャンペーンを運用できるようになります。

2024年7月31日以降、AppsFlyerで記録・計測されるのは、アドネットワークが承認した代理店からのトラフィックのみです。未承認のトラフィックに対して、AppsFlyerは403（Forbidden）を返します。

<div id="note" />

> 📘 **注意**
>
> * この制限は、<Anchor target="_blank" href="/marketers/ja/docs/self-reporting-networks-srns">SRN</Anchor>を利用する代理店には適用されません。
> * このページにアクセスできるのは、管理者のみです。
> * 承認済み代理店リストには、最大200社を登録できます。

<Image align="center" alt="authorized-agencies-5.jpg" src="https://files.readme.io/10012bde55cffa967f2e581420a9c32b7ce8b9cb120e203ba230bf7f271b0d9a-25977984018833.jpg" />

<div id="manage-authorized-agencies" />

## 承認済み代理店の管理

<strong>［Authorized agencies（承認済み代理店）］</strong>画面では、代理店の追加、自社ネットワークでのキャンペーン運用を承認した代理店の一覧表示、承認しない代理店の削除を行えます。画面は、以下の2つの領域で構成されています。

* 左側：新しい代理店の追加
* 右側：
  * 承認済み代理店の一覧表示
  * 代理店の削除

**承認済み代理店の画面にアクセスするには：**

1. 上部バーのアカウントメニュー（メールアドレスのドロップダウンメニュー）を開き、<strong>［Security center（セキュリティセンター）］</strong>を選択します。
2. <strong>［Authorized agencies（承認済み代理店）］</strong>セクションで、<strong>［Manage authorized agencies（承認済み代理店を管理）］</strong>をクリックします。

<div id="add-an-agency-to-the-list" />

### リストへの代理店の追加

1. <strong>［Authorized agencies（承認済み代理店）］</strong>画面の左側に、代理店IDを入力します。
2. <strong>［Add to list（リストに追加）］</strong>をクリックします。画面の右側に代理店が表示されます。
3. ［任意］ほかの代理店も追加する場合は、手順1～2を繰り返します。
4. <strong>［Save list（リストを保存）］</strong>をクリックします。

<div id="note-1" />

> 📘 **注意**
>
> 有効な代理店IDを入力してください。例：（af\_prt=）`my_agency_123`

<div id="delete-an-agency-from-the-list" />

### リストからの代理店の削除

1. <strong>［Authorized agencies（承認済み代理店）］</strong>画面の右側で、削除する代理店にカーソルを合わせ、ゴミ箱アイコンをクリックします。
2. 削除を確定します。代理店の削除が完了したことが表示されます。
3. ［任意］ほかの代理店も削除する場合は、手順1～2を繰り返します。

<div data-zendesk-anchors="overview=%E6%A6%82%E8%A6%81 h_01HJR00RGQ2PK3T8BB2ZG3PFQN=%E6%A6%82%E8%A6%81 h_01HJR00RGQX0CQEHDS9BHBGJD4=%E6%B3%A8%E6%84%8F accessing-the-allowlists=%E6%89%BF%E8%AA%8D%E6%B8%88%E3%81%BF%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E7%AE%A1%E7%90%86 h_01HZZ5FP1560HJYDVDNSJ8WAAP=%E6%89%BF%E8%AA%8D%E6%B8%88%E3%81%BF%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E7%AE%A1%E7%90%86 add-an-agency-to-the-list=%E3%83%AA%E3%82%B9%E3%83%88%E3%81%B8%E3%81%AE%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E8%BF%BD%E5%8A%A0 h_01HZZ691KMKTYVAETT4RM3AD97=%E3%83%AA%E3%82%B9%E3%83%88%E3%81%B8%E3%81%AE%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E8%BF%BD%E5%8A%A0 h_01HZZ7QGY0VTS0FY0HJJAZ2AXV=%E6%B3%A8%E6%84%8F-1 h_01HJR00RGQ4ZEGE0RDK01S5SQQ=%E3%83%AA%E3%82%B9%E3%83%88%E3%81%8B%E3%82%89%E3%81%AE%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%AE%E5%89%8A%E9%99%A4" />
