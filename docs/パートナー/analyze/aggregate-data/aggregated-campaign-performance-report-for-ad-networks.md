---
title: アドネットワーク向け集計キャンペーンパフォーマンスレポート
metadata:
  keywords:
    - Ad Networks
    - Partners
    - Marketing Analytics
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-nohar-avigal
    - Marketing Analytics
    - Ad Networks
  created_at: '2021-05-30T12:34:03Z'
  edited_at: '2026-11-12T12:01:39Z'
  id: 360020834237
  locale: ja
  section: Aggregate data
  section_id: 6551715006353
  url: https://support.appsflyer.com/hc/ja/articles/360020834237
---
> **概要**：アドネットワークは、集計パフォーマンスレポート（コホートレポートとも呼ばれます）をBIシステムに取り込み、7日間リテンションKPIなどのキャンペーンパフォーマンス指標を算出可能です。

<div id="aggregated-campaign-performance-report" />

## 集計キャンペーンパフォーマンスレポート

このレポートには、特定のイベントを実行したユニークユーザー数など、キャンペーンのパフォーマンスデータが含まれます。アドネットワークは、このデータを自社のBIシステムで活用し、広告主のKPIを踏まえたキャンペーンのパフォーマンス指標を算出できます。レポートは、<Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners">Data Locker for Partners</Anchor>で毎日提供されます。

**このレポートが必要な理由**

iOS 14.5より前は、AppsFlyerから送信されるポストバックに、ユニークユーザー単位のイベント指標を算出するのに十分なデータが含まれていました。

iOS 14.5以降は、広告主が高プライバシー一括設定（AAP）を導入している場合、同意していないユーザーのポストバックにユーザー識別子が含まれません。識別子がないと、7日目リテンションなどのユニークユーザー指標を算出できません。ユニークユーザー指標がないと、キャンペーンの最適化が難しくなるだけでなく、広告主と共通のリテンション目標を設定することも難しくなります。

**レポートの内容**

レポートでは、ディメンションごとに可能な限り細かい粒度で、次のパフォーマンス指標が提供されます：

* 収益
* 特定のイベントが実行された回数
* イベントを実行したユニークユーザー数
* <Anchor target="_blank" href="https://docs.google.com/spreadsheets/d/e/2PACX-1vS89RlkFIss7uARroJcOcX1rU6gUmZ2ySYwfTprg9GaA2BYnvDPVqWmOicea1wrBnNuGgEuLPwzL_ac/pub?gid=0&single=true&output=csv">サンプルレポート</Anchor>

**レポートの入手方法**

* Data Locker for Partnersで提供されます。レポートは、<Anchor target="_blank" href="/marketers/ja/docs/about-data-freshness-and-timezone-support#daily">UTC基準の日次</Anchor>で更新されます。
* データの共有を開始する前に、広告主がダッシュボードで[権限を付与](/docs/aggregated-campaign-performance-report-for-ad-networks#permission-to-get-aggregated-performance-data)しておく必要があります。

<div id="about-the-report" />

## レポートについて

<div id="report-structure" />

<Accordion title="レポートの構造">

<div id="dimensions" />

#### ディメンション

<Table>
  <thead>
    <tr>
      <th>
        フィールド名
      </th>
      <th>
        備考
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        app\_id
      </td>
      <td>

      </td>
    </tr>
    <tr>
      <td>
        media\_source
      </td>
      <td>

      </td>
    </tr>
    <tr>
      <td>
        conversion\_type
      </td>
      <td>
        * 取りうる値：install、re-engagement、re-attribution
        * 対応するポストバックマクロ：is\_retargeting
      </td>
    </tr>
    <tr>
      <td>
        attributed\_touch\_type
      </td>
      <td>
        取りうる値：click、impressions、pre-install、unknown、tv、null
      </td>
    </tr>
    <tr>
      <td>
        days\_post\_attribution
      </td>
      <td>
        アトリビューションイベントからの経過日数。  
        最大日数は180日です。

        ヒントリテンションやKPI日数を計算するときに使います。
      </td>
    </tr>
    <tr>
      <td>
        event\_date
      </td>
      <td>
        イベントが発生した日付。

        形式：yyyy-mm-dd
      </td>
    </tr>
    <tr>
      <td>
        conversion\_date
      </td>
      <td>
        形式：yyyy-mm-dd
      </td>
    </tr>
    <tr>
      <td>
        event\_name
      </td>
      <td>
        イベントを識別します。イベント名には、特定の意味を持つものと、広告主がアプリ内で設定したアプリ内イベントに対応するものがあります。

        | event\_name | ユーザーの行動 |
        | --- | --- |
        | af\_conversion | コンバージョンしました。インストール、リエンゲージメント、リアトリビューションのどれに当たるかは、conversion\_typeで判別できます。 |
        | af\_sessions | アプリを開きました |
        | af\_uninstall | アプリをアンインストールしました |
        | 広告主が定義したアプリ内イベント | アプリ内でイベントを実行しました。アプリ内イベント名は、パートナーのイベント名にはマッピングされません。 |
      </td>
    </tr>
    <tr>
      <td>
        campaign
      </td>
      <td>
        キャンペーン階層
      </td>
    </tr>
    <tr>
      <td>
        campaign\_id
      </td>
      <td>
        キャンペーン階層
      </td>
    </tr>
    <tr>
      <td>
        adset
      </td>
      <td>
        キャンペーン階層
      </td>
    </tr>
    <tr>
      <td>
        adset\_id
      </td>
      <td>
        キャンペーン階層
      </td>
    </tr>
    <tr>
      <td>
        ad
      </td>
      <td>
        キャンペーン階層
      </td>
    </tr>
    <tr>
      <td>
        ad\_id
      </td>
      <td>
        キャンペーン階層
      </td>
    </tr>
    <tr>
      <td>
        channel
      </td>
      <td>
        キャンペーン階層
      </td>
    </tr>
    <tr>
      <td>
        site\_id
      </td>
      <td>
        キャンペーン階層
      </td>
    </tr>
    <tr>
      <td>
        {"is_primary_"} attribution
      </td>
      <td>
        リターゲティングデータの識別と重複排除に使用します
      </td>
    </tr>
    <tr>
      <td>
        country\_code
      </td>
      <td>
        ユーザーのIPアドレスから取得
      </td>
    </tr>
    <tr>
      <td>
        agency
      </td>
      <td>
        空欄の場合、関連する広告代理店はありません
      </td>
    </tr>
    <tr>
      <td>
        Keywords
      </td>
      <td>
        [2022年4月27日から利用可能] ユーザーがオンライン検索で使用した語句。アドネットワークから報告された値
      </td>
    </tr>
    <tr>
      <td>
        Keyword ID
      </td>
      <td>
        [2022年4月27日から利用可能] アドネットワークから返されるKeyword ID。
      </td>
    </tr>
  </tbody>
</Table>

<div id="metrics" />

#### 指標

| 名前 | フィールド | イベントを実行したユニークユーザー |
| --- | --- | --- |
| ユニークユーザー | unique\_users | イベントを実行したユニークユーザー数 |
| 収益 | revenue\_usd | 累計収益（USD）。たとえば、$100.00は100と表されます。 |
| event\_count | event\_count | イベントの発生回数 |

</Accordion>

<div id="bi-developer-considerations" />

<Accordion title="BI開発者向けの留意点">

**レポートに含まれるデータの範囲**

レポートには、ユーザーのアトリビューション、インストール、リアトリビューション、リエンゲージメントと、それらに関連するアプリ内イベントが含まれます。

データを取り込む際は、キャンペーンの種類ごとにデータを分けるロジックを組み込む必要があります。具体的には、ユーザー獲得（インストール）とリターゲティング（リエンゲージメント）に分けます。分類には、conversion\_typeフィールドとis\_primary\_attributionフィールドを使います。詳しくは、<Anchor target="_blank" href="/marketers/ja/docs/resolve-retargeting-double-attribution">リターゲティングイベントの二重アトリビューション</Anchor>を参照してください。

**フィールドに関する留意点**

* リテンション指標を簡単に計算するには、アトリビューション後の経過日数を使います。
* キャンペーン名とキャンペーンIDのディメンションでユニークユーザー数を計算する場合：キャンペーン名の粒度が不要であれば、キャンペーンIDでユニークユーザー数を合計すれば、正しい指標が得られます。
* キャンペーン階層のフィールドを使って、データを集計できます。
* アプリ内イベントには広告主側のイベント名が使われ、アドネットワークのイベント名にはマッピングされません。マッピング情報は、広告主に提供を依頼するか、ダッシュボードで確認してください。詳しくは、<Anchor target="_blank" href="/marketers/ja/docs/set-up-an-integrated-partner#g-in-app-event-postback-configuration">パートナーのアプリ内イベントマッピング</Anchor>を参照してください。
* USD建ての収益は、イベント発生日の為替レートで計算されます。
* 広告収益イベントは、取得可能な場合に含まれますが、反映までに最大5日の遅延があります。

**全般的な留意点**

* データの鮮度：日次（UTC 08:00以降）。データは、Data Lockerのh=23フォルダに書き込まれます。
* 提供されるデータは、AppsFlyerがアトリビューションしたユーザージャーニーのアトリビューションデータです。つまり、iOSのポストバックで報告されるSKAdNetworkのデータは、このデータセットに含まれません。
* データは、複数のアプリを含むファイルに格納されます。アプリの識別にはapp\_idフィールドを使います。
* 特定のアプリのデータが取得できない場合は、広告主から必要な権限が付与されているか確認してください。

</Accordion>

<div id="retention-report-considerations" />

<Accordion title="リテンションレポートに関する留意点">

リテンション指標（たとえば7日目リテンション）を作成するには、次のフィールドにフィルターを設定します：

* days\_post\_install=7
* event\_name=af\_session
* 必要に応じてconversion\_type
* <Anchor target="_blank" href="/marketers/ja/docs/resolve-retargeting-double-attribution">重複したリターゲティングイベント</Anchor>を含めないようにするには、is\_primary\_attribution=trueを指定するか、conversion\_typeでインストールのみに絞り込みます。
* グループ化：キャンペーンと、必要に応じてその他のディメンション
* 合計：unique\_users\_count

ディメンションを追加または削除すると、粒度の異なる指標を取得できます。

</Accordion>

<div id="permissions" />

## 権限

アドネットワークは、ここに記載した権限の付与を、広告主に依頼する必要があります。この手順は、広告主がアプリごとに1回行う必要があります。

<div id="permission-to-get-aggregated-performance-data" />

<Accordion title="集計パフォーマンスデータを取得するための権限">

広告代理店が指定（有効化）したアドネットワークの場合、代理店は権限を付与できません。代理店は、広告主に権限の付与を依頼する必要があります。

**アドネットワークが集計パフォーマンスデータを取得できるようにするには：**

1. AppsFlyerのサイドメニューで、**連携** > **連携済みパートナー**を選択します。
2. パートナーを検索して選択します。
3. **連携を設定**をクリックします。連携の設定ページが表示されます。
4. **パートナーを有効化**がオンになっていることを確認します。オフの場合、データは共有されません。
5. **権限**タブに移動します。
6. アドネットワーク向けの次の権限をオンにします：
   * **集計コンバージョンデータへのアクセス**。
   * **集計アプリ内イベントデータへのアクセス**。
   * **集計収益データへのアクセス**。
7. **権限を保存**をクリックします。
8. アドネットワークに、権限を付与したことを連絡します。
9. アプリが複数ある場合は、パートナーと連携しているアプリごとに、この手順を繰り返します。

</Accordion>

<div data-zendesk-anchors="aggregated-campaign-performance-report=%E9%9B%86%E8%A8%88%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E3%83%91%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%B3%E3%82%B9%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 h_01HM8SQ5RE1FGQDY6V1A8MMEQX=%E9%9B%86%E8%A8%88%E3%82%AD%E3%83%A3%E3%83%B3%E3%83%9A%E3%83%BC%E3%83%B3%E3%83%91%E3%83%95%E3%82%A9%E3%83%BC%E3%83%9E%E3%83%B3%E3%82%B9%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88 about-the-report=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01HM8SQ5REM6MW5GBRSXTF0N73=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AB%E3%81%A4%E3%81%84%E3%81%A6 h_01HM8SQ5RETK7HCPZGGX8KX9VG=report-structure dimensions=%E3%83%87%E3%82%A3%E3%83%A1%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%B3 h_01HM8SQ5RE11PW6HGTWGC2AGR5=%E3%83%87%E3%82%A3%E3%83%A1%E3%83%B3%E3%82%B7%E3%83%A7%E3%83%B3 metrics=%E6%8C%87%E6%A8%99 h_01HM8SQ5RGQEH6G6W75FVWJKSP=%E6%8C%87%E6%A8%99 h_01HM8SQ5RGCGTWTSRHB8B4FSY2=bi-developer-considerations h_01HM8SQ5RG4JEE75F6CBTFCBB5=retention-report-considerations permissions=%E6%A8%A9%E9%99%90 h_01HM8SQ5RGNXENZ89GD74KJWH2=%E6%A8%A9%E9%99%90 h_01HM8SQ5RGQADHTEP5ED3W87VZ=permission-to-get-aggregated-performance-data" />
