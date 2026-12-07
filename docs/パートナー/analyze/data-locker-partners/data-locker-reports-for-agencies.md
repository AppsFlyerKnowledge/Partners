---
title: 代理店向けData Lockerレポート
metadata:
  keywords:
    - Agencies
    - Partners
    - Data Locker
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-rona-einat
    - Data Locker
    - Agencies
  created_at: '2022-03-02T09:16:03Z'
  edited_at: '2026-11-12T12:01:51Z'
  id: 4543231254417
  locale: ja
  section: Data Locker
  section_id: 6551591547409
  url: https://support.appsflyer.com/hc/ja/articles/4543231254417
---
> **概要**：本記事に記載するレポートは、代理店のData Lockerで利用できます。データの共有を受けるには、広告主（アプリ所有者）から、本記事で説明するデータアクセス権限を付与してもらう必要があります。

<div id="data-locker-reports-for-agencies" />

## 代理店向けData Lockerレポート

データ共有には、以下の原則が適用されます。

* **非オーガニックデータ：** 当該代理店がアトリビューション先である必要があります。代理店がアトリビューション先となるトラフィックは、af\_prtフィールドで判別されます。
* **オーガニックデータ**：広告主から明示的に権限を付与してもらう必要があります。
* **Data Locker**：広告主側での契約は不要です。
* ［近日対応予定］ほかのパートナーがアトリビューション先となる非オーガニックデータ。

<div id="permissions-required-per-report-granted-by-the-advertiser" />

### レポートごとに必要な権限（広告主が付与）

レポートごとに必要な権限は、以下の表のとおりです。代理店から広告主に、以下の手順の実施を依頼してください。

**広告主が代理店に権限を付与する手順：**

1. この操作は、必要な権限を持つ広告主のチームメンバーが実施する必要があります。
2. AppsFlyerで、**［連携］** > <strong>［連携済みパートナー］</strong>に移動します。
3. 対象の連携パートナー（代理店）を選択します。
4. <strong>［権限］</strong>タブに移動します。
5. 以下の表を参考に、データアクセス権限を付与します。自社のデータ共有ポリシーに従って権限を付与してください。

<div id="reports-available-to-agencies" />

#### 代理店が利用できるレポート

<table><thead><tr><th><span>レポートの種類（トピック）</span></th><th>必要な権限（広告主が付与）</th><th><span>更新頻度\*</span></th></tr></thead><tbody><tr><td><a href="/marketers/ja/docs/cohort-analytics-via-data-locker" target="_blank">コホート ｜ 統合</a></td><td><ul><li>リテンション・コホートレポートへのアクセス</li><li>オーガニック集計データへのアクセス</li><li>［近日対応予定］ほかのパートナーがアトリビューション先となるデータ</li></ul></td><td>日次 </td></tr><tr><td><a href="/marketers/ja/docs/cohort-analytics-via-data-locker" target="_blank">コホート ｜ ユーザー獲得</a></td><td><ul><li>リテンション・コホートレポートへのアクセス</li><li>オーガニック集計データへのアクセス</li><li>［近日対応予定］ほかのパートナーがアトリビューション先となるデータ</li></ul></td><td>日次</td></tr><tr><td><a href="/marketers/ja/docs/cohort-analytics-via-data-locker" target="_blank">コホート ｜ リターゲティング</a></td><td><ul><li>リテンション・コホートレポートへのアクセス</li><li>オーガニック集計データへのアクセス</li><li>［近日対応予定］ほかのパートナーがアトリビューション先となるデータ</li></ul></td><td>日次 </td></tr><tr><td colspan="3"><p><strong><span>更新頻度の説明</span></strong></p><p><strong><span>日次</span></strong><span>：</span></p><ul><li><span>レポートはh=23フォルダに配信されます。</span></li><li><span>通常、翌日の09:00～12:00（UTC）までに、前日分のh=23フォルダで利用可能になります。</span></li><li><span>たとえば、月曜日に発生したデータのレポートは、月曜日のh=23フォルダに保存されます。</span></li><li> <span>このデータは、火曜日の以下の時刻以降に利用できます。</span><ul><li><span>キャンペーンパフォーマンスの集計：10:00（UTC）以降。</span></li><li><span>広告収益データ：21:00（UTC）以降。</span></li><li><span>ブロックされたクリックとインプレッション、およびクリック署名の検証に失敗したデータ：07:00（UTC）以降。</span></li></ul></li></ul></td></tr></tbody></table>

<div data-zendesk-anchors="data-locker-reports-for-agencies=%E4%BB%A3%E7%90%86%E5%BA%97%E5%90%91%E3%81%91data-locker%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HE7RC367DWWDQHAVFSKV6VEK=%E4%BB%A3%E7%90%86%E5%BA%97%E5%90%91%E3%81%91data-locker%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 permissions-required-per-report-granted-by-the-advertiser=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%94%E3%81%A8%E3%81%AB%E5%BF%85%E8%A6%81%E3%81%AA%E6%A8%A9%E9%99%90%E5%BA%83%E5%91%8A%E4%B8%BB%E3%81%8C%E4%BB%98%E4%B8%8E h_01HE7RC367NTSVESAYE69Q7NJY=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%94%E3%81%A8%E3%81%AB%E5%BF%85%E8%A6%81%E3%81%AA%E6%A8%A9%E9%99%90%E5%BA%83%E5%91%8A%E4%B8%BB%E3%81%8C%E4%BB%98%E4%B8%8E reports-available-to-agencies=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%8C%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HE7RC368VVM3SMDN7S8YV6DY=%E4%BB%A3%E7%90%86%E5%BA%97%E3%81%8C%E5%88%A9%E7%94%A8%E3%81%A7%E3%81%8D%E3%82%8B%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88" />
