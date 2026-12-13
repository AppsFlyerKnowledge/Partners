---
title: 連携済みパートナーのダッシュボード
metadata:
  keywords:
    - partner login
    - partner dashboard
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
  created_at: '2016-08-08T08:11:38Z'
  edited_at: '2026-11-12T12:01:41Z'
  id: 212955423
  locale: ja
  section: Aggregate data
  section_id: 6551715006353
  url: https://support.appsflyer.com/hc/ja/articles/212955423
---
> **概要：** 連携済みパートナーは、ダッシュボードとレポートで、あなたのアドネットワークに成果が紐づいたキャンペーントラフィックを確認・分析できます。

<div id="using-the-appsflyer-dashboard" />

## AppsFlyerダッシュボードの使い方

**AppsFlyerにログインするには**：

1. <Anchor target="_blank" href="https://hq1.appsflyer.com/auth/login">ログインページ</Anchor>（[https://hq1.appsflyer.com/auth/login](https://hq1.appsflyer.com/auth/login)）にアクセスします。  
   ログインすると、アプリの一覧が表示されます。
2. 一覧からアプリを選択するか、検索します。  
   注意：必要なアプリが表示されない場合は、広告主に<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#permissions-tab">アドネットワーク権限</Anchor>の付与を依頼してください。広告主は、AppsFlyerダッシュボードの権限タブから付与できます。

<div id="overview-dashboard" />

## オーバービューダッシュボード

キャンペーンのパフォーマンス指標とグラフは、オーバービューダッシュボードで確認できます。このダッシュボードには、ユーザー獲得（UA）キャンペーン用とリターゲティングキャンペーン用の表示タイプがあります。

<div id="report-access" />

## レポートへのアクセス

レポートデータを表示するには：

* サイドメニューで次のいずれかを選択します：
  * <Anchor target="_blank" href="/marketers/ja/docs/raw-data-export-page">Raw Data Export</Anchor>
  * <Anchor target="_blank" href="/marketers/ja/docs/aggregated-data-export-page">集計データ出力</Anchor>  
    レポート画面が開きます。

<div id="note" />

> 📘 **注意**
>
> * ローデータレポートには、パートナーに成果が紐づいたポストバックのローデータのみが表示されます。
> * Protect360の契約がある場合、広告主が **<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#access-protect360-dashboard-raw-data">Protect360ダッシュボードとローデータ</Anchor>** の権限を付与すると、パートナーはProtect360のローデータレポートも利用できます。
> * このレポートには、**イベント値**のデータは含まれません。イベント値は、次のいずれかの方法で取得できます：
>
> * * 広告主にアプリ内イベントのローデータレポートの提供を依頼する
>   * ポストバックURLに`(event-value)`<Anchor target="_blank" href="/partners/ja/docs/postback-macros-for-ad-networks">マクロを追加する</Anchor>

<div id="using-postback-reports" />

### ポストバックレポートの活用

インストールとアプリ内イベントの<Anchor target="_blank" href="/marketers/ja/docs/raw-data-reporting-overview#postbacks">ポストバックレポート</Anchor>を使うと、「欠落したアクション」を特定できます。欠落したアクションとは、広告主のローデータにはユーザーのアクションが記録されているのに、アドネットワーク側には記録されていないものを指します。

該当するポストバックレポートをダウンロードし、**Postback URL**と**Postback HTTP Response Code**のフィールドを確認します。

* レスポンスコードが200の場合は、AppsFlyerがポストバックを送信し、アドネットワークから受信確認が返されています。
* レスポンスコードがない場合は、AppsFlyerはポストバックを送信したものの、応答が返されていません。 **Postback Error Message**フィールドに、問題の内容が記載されます。

<Image align="center" alt="" src="https://files.readme.io/e846104ebdd43b6bdd5c635e645ba5806aa152e6fa84d92f957b754b22fd819a-360005578257.png" />

<div id="viewing-configuration-settings-and-data" />

## 設定内容とデータの確認

現在の設定内容を確認するには、画面左側の**連携済みパートナー**をクリックします。権限がなくても、設定内容を閲覧できる場合があります（読み取り専用モード）。

アドネットワークが自社のダッシュボードで設定内容を確認できるのは、広告主が設定した場合のみです。 

広告代理店は、広告主から必要な権限を付与されていれば、アドネットワークの設定を行えます。なお、**広告代理店が設定した場合、アドネットワーク側では非アクティブと表示されます**。

<div id="permissions" />

## 権限

**権限**タブでは、広告主が<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#permissions-tab">アドネットワークにさまざまな種類の権限を付与</Anchor>できます。

<div id="enabling-permissions" />

### 権限の有効化

最初のステップは、広告主が権限を有効にすることです。具体的には、**アドネットワーク権限**をオンにします。この設定をオンにすると、次のようになります：

1. アプリがアドネットワークのアカウントに表示されます。
2. アドネットワークアカウントの管理者が、広告主のアプリのダッシュボードを閲覧できるようになります。この時点で閲覧できるのは、管理者のみです。チームメンバーにもアプリのダッシュボードを閲覧してもらうには、広告主がそのメンバーに権限を付与する必要があります。
3. アプリのダッシュボードを閲覧する権限は、アドネットワークにのみ付与されます。

<div id="granting-permissions-to-ad-network-team-members" />

### アドネットワークのチームメンバーへの権限付与

チームメンバーにもアプリのダッシュボードを閲覧してもらうには、広告主がそのメンバーに権限を付与する必要があります。

1. 権限を付与したいチームメンバーのメールアドレスを、広告主に伝えます。
2. その後、広告主が<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#permissions-tab">該当メンバーをアドネットワークとの連携に追加</Anchor>します。

<div id="granting-additional-permissions" />

### 追加権限の付与

広告主は、アドネットワークとそのチームメンバーに、次の項目を閲覧するための追加権限を付与できます：

* 連携パラメータの設定
* アプリ内イベントポストバックの設定
* リテンションレポート
* ロイヤルユーザー
* アプリ内イベント
* 収益
* Protect360ダッシュボードとローデータ（Protect360を契約している場合のみ利用可能）

これらの権限を付与してもらうには、広告主に連絡してください。広告主が連携済みパートナーの一覧から該当のアドネットワークを選択し、権限タブ内の該当セクションへのアクセスを付与します。

広告主がアドネットワークにアトリビューションリンクの設定とアプリ内イベントのマッピングを許可すると、アドネットワークは該当するタブを開いて設定を変更できるようになります。

<div id="note-1" />

> 📘 **注意**
>
> * 広告主とアドネットワークのどちらが設定した内容でも、設定を変更すると現在の設定が上書きされます。
> * 広告代理店は設定にアドネットワークのチームメンバーを追加できますが、アドネットワークに権限を付与できるのはアプリオーナーのみです。

広告主から連携パラメータの設定に関する権限を付与されると、メインダッシュボードの左側にある**連携済みパートナー**を選択して、設定内容を確認できます。

リテンションレポートの権限を付与されている場合は、メインダッシュボードの左側にある**リテンション**を選択して、レポートにアクセスできます。

<div data-zendesk-anchors="using-the-appsflyer-dashboard=appsflyer%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89%E3%81%AE%E4%BD%BF%E3%81%84%E6%96%B9 h_01HCF5VPHN5RRQFXVJJFPFQBSW=appsflyer%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89%E3%81%AE%E4%BD%BF%E3%81%84%E6%96%B9 overview-dashboard=%E3%82%AA%E3%83%BC%E3%83%90%E3%83%BC%E3%83%93%E3%83%A5%E3%83%BC%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 h_01HCF5VPHNXBQZNF9MNEVCQ243=%E3%82%AA%E3%83%BC%E3%83%90%E3%83%BC%E3%83%93%E3%83%A5%E3%83%BC%E3%83%80%E3%83%83%E3%82%B7%E3%83%A5%E3%83%9C%E3%83%BC%E3%83%89 report-access=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01HCF5VPHN08CV555KDHB7QP1Z=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%B8%E3%81%AE%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9 h_01HCF5VPHN3REJ2FPD8386Z92S=%E6%B3%A8%E6%84%8F using-postback-reports=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E6%B4%BB%E7%94%A8 h_01HCF5VPHN8RV3GBX1NNFX10P0=%E3%83%9D%E3%82%B9%E3%83%88%E3%83%90%E3%83%83%E3%82%AF%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E6%B4%BB%E7%94%A8 viewing-configuration-settings-and-data=%E8%A8%AD%E5%AE%9A%E5%86%85%E5%AE%B9%E3%81%A8%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E7%A2%BA%E8%AA%8D h_01HCF5VPHNSW9X7SNQPC17Q45A=%E8%A8%AD%E5%AE%9A%E5%86%85%E5%AE%B9%E3%81%A8%E3%83%87%E3%83%BC%E3%82%BF%E3%81%AE%E7%A2%BA%E8%AA%8D permissions=%E6%A8%A9%E9%99%90 h_01HCF5VPHN6AJ7SE6MGW57BPW8=%E6%A8%A9%E9%99%90 enabling-permissions=%E6%A8%A9%E9%99%90%E3%81%AE%E6%9C%89%E5%8A%B9%E5%8C%96 h_01HCF5VPHNRCQ5P3MZF9S5RWZW=%E6%A8%A9%E9%99%90%E3%81%AE%E6%9C%89%E5%8A%B9%E5%8C%96 granting-permissions-to-ad-network-team-members=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AE%E3%83%81%E3%83%BC%E3%83%A0%E3%83%A1%E3%83%B3%E3%83%90%E3%83%BC%E3%81%B8%E3%81%AE%E6%A8%A9%E9%99%90%E4%BB%98%E4%B8%8E h_01HCF5VPHP2EXY705GW2VM5YMA=%E3%82%A2%E3%83%89%E3%83%8D%E3%83%83%E3%83%88%E3%83%AF%E3%83%BC%E3%82%AF%E3%81%AE%E3%83%81%E3%83%BC%E3%83%A0%E3%83%A1%E3%83%B3%E3%83%90%E3%83%BC%E3%81%B8%E3%81%AE%E6%A8%A9%E9%99%90%E4%BB%98%E4%B8%8E granting-additional-permissions=%E8%BF%BD%E5%8A%A0%E6%A8%A9%E9%99%90%E3%81%AE%E4%BB%98%E4%B8%8E h_01HCF5VPHPHS8QQBMVTGV7B4VJ=%E8%BF%BD%E5%8A%A0%E6%A8%A9%E9%99%90%E3%81%AE%E4%BB%98%E4%B8%8E h_01HCF5VPHPCD52R9222AFQH176=%E6%B3%A8%E6%84%8F-1" />
