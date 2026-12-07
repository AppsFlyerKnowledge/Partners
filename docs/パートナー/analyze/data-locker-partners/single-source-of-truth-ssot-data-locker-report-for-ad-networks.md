---
title: アドネットワーク向けSSOT（Single Source of Truth）Data Lockerレポート
metadata:
  keywords:
    - Advertisers
    - Ad Networks
    - Partners
    - Marketers
    - SKAdNetwork (SKAN)
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-gil-or
    - Marketers
    - SKAdNetwork (SKAN)
    - Ad Networks
  created_at: '2024-07-31T19:51:34Z'
  edited_at: '2026-11-12T12:01:59Z'
  id: 27168206416017
  locale: ja
  section: Data Locker
  section_id: 6551591547409
  url: https://support.appsflyer.com/hc/ja/articles/27168206416017
---
> **概要：** Data LockerのSSOT（Single Source of Truth）レポートは、IDマッチングやSKANなど、異なるアトリビューション手法のデータを統合し、アプリキャンペーンの成果を一元的かつ正確に把握できるようにします。  このデータをBIシステムに取り込むことで、より正確なデータに基づいた分析が可能になります。

<div id="note" />

> 📘 **注意**
>
> * データの共有を受けるには、広告主が管理画面で[権限](/docs/single-source-of-truth-ssot-data-locker-report-for-ad-networks#permissions)を付与する必要があります。
> * SSOT Data Lockerレポートには、アクティビティベースではなく、LTVベースのデータが含まれます。つまり、特定の日に発生したアプリ内の行動やイベントを集計するのではなく、すべてのタッチポイントを通じたユーザーの生涯価値を表すデータです。

<div id="what-is-data-locker" />

## Data Lockerとは

Data Lockerは、AWS、GCS、Snowflakeなどの主要なクラウドプラットフォームに、データを直接、安全に配信するソリューションです。社内のBIシステムにデータを簡単に取り込んで活用でき、包括的な分析やレポート作成が可能になります。<Anchor target="_blank" href="/partners/ja/docs/data-locker-for-partners">詳細はこちら</Anchor>。

<div id="what-is-single-source-of-truth-ssot" />

## SSOT（Single Source of Truth）とは

SSOT（Single Source of Truth）は、IDマッチングやSKANなど、異なるアトリビューション手法のデータを統合することで、データの分断を解消し、アプリキャンペーンの成果を一元的かつ正確に把握できるようにするソリューションです。<Anchor target="_blank" href="/marketers/ja/docs/single-source-of-truth-ssot-guide-for-ios-attribution">詳細はこちら</Anchor>。

<div id="benefits-of-ssot-reports-in-data-locker" />

## Data LockerでSSOTレポートを利用するメリット

SSOTレポートでは、広告主が成果の分析・計測に使用しているものと同じデータを確認できます。

* **アトリビューションの全体像を正確に把握：** SSOTが、異なるアトリビューション手法で得られたデータを統合し、複数の手法で計測されたインストールの重複集計を防ぎます。これにより、実際のユーザー行動とアトリビューション結果を正確に反映したデータを得られます。
* **BIシステムへのデータ取り込み：** SSOTの集計データを、社内のBIシステムに効率的かつ正確に取り込めます。アトリビューション、アプリ内イベント、収益のデータが、すべてのディメンションと指標を含めて提供されます。

<div id="setting-up-data-locker" />

<Accordion title="Data Lockerの設定">

以下の手順でData Lockerを設定します。設定の変更は3時間以内に反映されます。

**事前準備：**

以下のうち、使用する保存先の設定を1つ以上完了してください。

* <Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#aws-storage">AWS</Anchor>バケット
* <Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#gcs-storage">GCS</Anchor>バケット
* ［Beta機能］<Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#yandex">Yandex</Anchor>バケット
* <Anchor target="_blank" href="/marketers/ja/docs/data-locker-cloud-service-setup#bigquery">BigQuery</Anchor>データウェアハウス

**![AppsFlyerAdmin_us-en.png](https://files.readme.io/d67fdedd94c56e8da776e590b12883503f47d36f0d58b996c4c64cc5d0e9c675-16281491712785.png) Data Lockerを設定するには、以下の手順を実行します。**

1. <Anchor target="_blank" href="https://hq1.appsflyer.com/auth/login">AppsFlyerのパートナー管理画面</Anchor>にログインします。
2. 次の場所に移動します。
   * **広告主**：**［レポート］** > <strong>［Data Locker］</strong>に移動します。
   * **マーケティングパートナー**：**アカウントメニュー** > <strong>［Data Locker］</strong>をクリックします。
3. <Anchor target="_blank" href="/marketers/ja/docs/data-locker-for-marketers?query=data%20locker%20for#set-up-data-locker">Data Lockerの設定手順</Anchor>のステップ3～16を実行します。

</Accordion>

<div id="permissions" />

<Accordion title="権限">

代理店が有効化したアドネットワークの場合、代理店からは権限を付与できません。代理店から広告主に、権限の付与を依頼する必要があります。

**アドネットワークがSSOT（Single Source of Truth）のデータを取得できるようにするには、以下の手順を実行します。**

1. AppsFlyerのサイドメニューから、**［連携］** > <strong>［連携済みパートナー］</strong>を選択します。
2. 対象のパートナーを検索して選択します。
3. <strong>［連携を設定］</strong>をクリックします。連携設定ページが表示されます。
4. <strong>［パートナーを有効にする］</strong>が有効になっていることを確認します。無効になっている場合、データは共有されません。
5. <strong>［権限］</strong>タブに移動します。
6. 以下のアドネットワーク権限を有効にします。
   * **［コンバージョンの集計データへのアクセス］**。
   * **［アプリ内イベントの集計データへのアクセス］**。
   * **［収益の集計データへのアクセス］**。
7. <strong>［権限を保存］</strong>をクリックします。
8. 権限を付与したことをアドネットワークに連絡します。
9. 複数のアプリがある場合は、当該パートナーと連携しているアプリごとに同じ手順を繰り返します。

</Accordion>

<div id="ssot-report-facts" />

<Accordion title="SSOTレポートの基本仕様">

| 項目 | 説明 |
| --- | --- |
| 利用できるレポート | 以下のレポートを利用できます。<ul><li>ユーザー獲得：ユーザー獲得チャネルをアトリビューション先として、コンバージョンを集計します。リエンゲージメント期間中に発生したインストール後のアクティビティも含まれます。</li><li>リターゲティング：以下に該当するイベントについて、リターゲティングチャネルをアトリビューション先として、コンバージョンを集計します。<ul><li>リアトリビューションによって発生したイベント</li><li>リエンゲージメント期間中に発生したイベント</li></ul></li><li>統合：AppsFlyerの<Anchor target="_blank" href="/marketers/ja/docs/resolve-retargeting-double-attribution">ダブルアトリビューション</Anchor>のルールに従って、最後に接触したチャネルをコンバージョンのアトリビューション先として集計します。つまり、リエンゲージメント期間中に発生したインストール後のアクティビティは、ユーザー獲得媒体ではなく、リターゲティング媒体のデータとして表示されます。</li></ul> |
| 集計対象期間 | インストール後7日間までのコホート指標を提供します。 |
| ディレクトリ構成 | ディレクトリは、インストール日ごとに整理されています。各インストール日のフォルダには、日々作成される複数のバージョンが含まれます。各バージョンには、そのインストール日の最新の累積データが反映されます。そのため、利用可能な最新バージョンのレポートのみを処理してください。<Anchor target="_blank" href="/marketers/ja/docs/single-source-of-truth-ssot-data-locker-report-for-marketers#ディレクトリ構造">詳細はこちら</Anchor> |
| レポートの構成 | レポートのスキーマ（含まれるディメンションと指標）は固定されており、変更できません。 |
| タイムゾーン | UTC |
| 更新頻度と提供時刻 | <ul><li>日次。</li><li>1日の終わりに当たる00:00（UTC）の時点で利用可能なデータを使用して、指標が計算されます。</li><li>SLA：新しいレポートは、16:00（UTC）までにData Lockerで利用可能になります。毎日、直近15日分の各インストール日について、新しいバージョンが作成されます。<Anchor target="_blank" href="/marketers/ja/docs/single-source-of-truth-ssot-data-locker-report-for-marketers#report-folder-hierarchy">詳細はこちら</Anchor></li></ul> |

</Accordion>

<div id="report-structure" />

## レポートの構成

レポートは、ディメンションと指標で構成されています。

指標には、アトリビューション、収益、イベントを実行したユニークユーザー数のデータが含まれます。

<div id="field-formats" />

<Accordion title="フィールドのデータ形式">

<Table>
  <thead>
    <tr>
      <th>
        形式名
      </th>
      <th>
        説明
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        String [n]（文字列）
      </td>
      <td>
        文字列の最大長を表します。通常、データの受信時にはフィールドの長さを制限しませんが、その後の処理でデータが切り詰められる場合があります。
      </td>
    </tr>
    <tr>
      <td>
        日時文字列
      </td>
      <td>
        日時は、次の形式の文字列で表されます。

        ```
        yyyy-mm-dd hh:mm:ss.
        ```

        例：

        ```
        2019-09-17 00:09:25
        ```
      </td>
    </tr>
    <tr>
      <td>
        Enum [n]（列挙型）
      </td>
      <td>
        列挙型のフィールドには、指定された値のみを格納できます。たとえば、selected\_currencyは3文字で、指定された通貨コードのみを格納できます。
      </td>
    </tr>
    <tr>
      <td>
        タイムスタンプ
      </td>
      <td>
        10桁のUNIXタイムスタンプ。例：  
        2020年8月4日07:25（UTC）は、次のように表されます。

        ```
         "timestamp": "1596525944"
        ```
      </td>
    </tr>
    <tr>
      <td>
        Boolean（真偽値）
      </td>
      <td>
        フィールドの値は、*TRUE*または*FALSE*です。
      </td>
    </tr>
    <tr>
      <td>
        Integer（整数）
      </td>
      <td>
        整数
      </td>
    </tr>
    <tr>
      <td>
        Float（浮動小数点数）
      </td>
      <td>
        小数点以下の値を持つことができる実数。
      </td>
    </tr>
  </tbody>
</Table>

</Accordion>

<div id="dimensions" />

<Accordion title="ディメンション">

<Table>
  <thead>
    <tr>
      <th>
        フィールド名
      </th>
      <th>
        説明
      </th>
      <th>
        形式
      </th>
    </tr>
  </thead>

  <tbody>
    <tr>
      <td>
        af\_ad\_id
      </td>
      <td>
        広告の識別子。キャンペーン階層の項目です。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        af\_ad
      </td>
      <td>
        広告名。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        af\_adset\_id
      </td>
      <td>
        広告セットの識別子。キャンペーン階層の項目です。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        af\_adset
      </td>
      <td>
        広告セット名。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        app\_id
      </td>
      <td>
        接頭辞「ID」を含むアプリID（広告主のアプリ）。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        attribution\_method
      </td>
      <td>
        イベントのアトリビューションに使用された手法。 AppsFlyerのアトリビューション手法、SKAdNetwork（SKAN）、オーガニックなどが該当します。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        attributed\_touch\_type
      </td>
      <td>
        設定される値：click、impression、null。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        campaign
      </td>
      <td>
        アドネットワークからAppsFlyerに送信されたキャンペーン名。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        af\_c\_id
      </td>
      <td>
        キャンペーンの識別子。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        days\_post\_attribution
      </td>
      <td>
        コンバージョンの発生日を基準にした経過日数です。個々のコンバージョンの発生時刻を基準にするものではありません。  
        ヒント：リテンションやKPIの集計対象日数の算出に使用します。
      </td>
      <td>
        int
      </td>
    </tr>
    <tr>
      <td>
        event\_name
      </td>
      <td>
        イベントを識別します。特定の意味を持つイベント名と、広告主がアプリに設定したアプリ内イベントの名前があります。

        | event\_name | ユーザーの行動 |
        | --- | --- |
        | af\_conversion | ユーザーがコンバージョンに至ったことを表します。 conversion\_typeを使用して、インストール、再ダウンロード、リアトリビューション、リエンゲージメントのいずれかを判別できます。 |
        | 広告主が定義したアプリ内イベント | アプリ内イベントを実行したことを表します。 |
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        geo
      </td>
      <td>
        ISOの国コード。 AppsFlyerの従来のアトリビューション手法ではユーザーのIPアドレスから判定されます。SKANでは、アドネットワークのデータで補完されるか、モデルによって推定されます。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        install\_date
      </td>
      <td>
        SKAN：ポストバックの到着時刻に基づいてAppsFlyerが推定します。

        AF：

        * UA：インストール後の初回起動
        * リターゲティング：リエンゲージメント / リアトリビューション後の初回起動
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        is\_primary\_attribution
      </td>
      <td>
        UA：True

        リターゲティング：リエンゲージメント期間中は、元の媒体（リエンゲージメント前の媒体）とリエンゲージメント媒体の両方がアトリビューション先になります。イベントがリエンゲージメント期間内に発生した場合は、以下の値になります。元の媒体はFALSE（プライマリアトリビューションではない）です。リエンゲージメント媒体はTRUEです。
      </td>
      <td>
        bool
      </td>
    </tr>
    <tr>
      <td>
        media\_source
      </td>
      <td>
        イベントのアトリビューション先となるアドネットワーク。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        selected\_currency
      </td>
      <td>
        アプリ設定で指定した3文字の通貨コード（USD、EURなど）。 ISO-4217形式です。 SSOTの管理画面で収益の表示に使用される通貨と同じです。
      </td>
      <td>
        string
      </td>
    </tr>
    <tr>
      <td>
        conversion\_type
      </td>
      <td>
        設定される値：  
        Install：ユーザーがアプリを初めてダウンロードし、起動した場合。  
        Re-attribution：ユーザーがアプリを再インストールし、新しいキャンペーンがアトリビューション先となった場合。  
        Re-download（SKAN）：ユーザーがアンインストール後に、アプリを再インストールした場合。  
        Re-engagement：ユーザーがリターゲティング広告に接触した後、アプリを再び起動した場合。
      </td>
      <td>
        string
      </td>
    </tr>
  </tbody>
</Table>

</Accordion>

<div id="metrics" />

<Accordion title="指標">

| Data Lockerのフィールド名 | 説明 | 形式 |
| --- | --- | --- |
| revenue\_selected\_currency | 選択した通貨での累積収益額。小数点以下は最大2桁です。  <br />例：event\_name=purchase、days\_post\_attribution=2の場合、インストール後2日目だけでなく、インストール後2日間に発生したpurchaseイベントの収益の合計を表します。 | double |
| revenue\_usd | 米ドルでの累積収益額。  <br />例：event\_name=purchase、days\_post\_attribution=2の場合、インストール後2日目だけでなく、インストール後2日間に発生したpurchaseイベントの収益の合計を表します。 | double |
| skan\_duplicates | SKANとAppsFlyerのほかの手法の両方で計測されたインストールは、SSOTデータでの重複集計を防ぐために除外されます。 | long |
| uninstalls\_count | アプリをインストールした後に、アンインストール（削除）したユーザーの数（ユーザー獲得レポートのみが対象）。 | long |
| unique\_users | イベントを実行したユニークユーザー数。累積値です。  <br />例：event\_name=purchase、days\_post\_attribution=2の場合、インストール後2日目だけでなく、インストール後2日間に購入したユニークユーザーの数を表します。 | int |

</Accordion>

<div id="modeled-data" />

<Accordion title="推定データ">

AppsFlyerは、SKAdNetworkの基本レポートでは得られないデータを、モデルによって推定します。

* コンバージョン値（CV）がNullの場合：SKANでは、ユーザーのプライバシーを保護するため、Appleが実際のデータを「Null」に置き換える場合があります。 SSOTでは、データが欠落しないように、これらのNull値をモデルによって推定します。<Anchor target="_blank" href="/marketers/ja/docs/skan-modeled-data#null-conversion-values">詳細はこちら</Anchor>。
* インストール後2日間を超える期間の指標：SKANでは、インストール後の最初の2日間を過ぎるとデータの粒度が制限されるため、精度が低下する場合があります。データの品質を維持するため、days\_post\_attributionが2を超える期間の収益と、アプリ内イベントを実行したユニークユーザー数は、モデルによって推定します。<Anchor target="_blank" href="/marketers/ja/docs/skan-modeled-data#revenue-ltv">詳細はこちら</Anchor>。

地域データ：SKANではデータの粒度が制限されるため、地域データが得られないことがよくあります。その場合は、効率的に成果を分析できるよう、モデルによってデータを推定します。<Anchor target="_blank" href="/marketers/ja/docs/skan-modeled-data#geo">詳細はこちら</Anchor>。

</Accordion>

<div id="partial-data" />

<Accordion title="集計途中のデータ">

直近のインストール日を分析する場合、インストール後7日間など、長い期間を対象とする指標は、まだ必要なデータが揃っていないことがあります。この場合も指標は表示されますが、集計途中のデータに基づく値となります。

データが揃うまでの目安は、以下のとおりです。

* レポートには、利用可能になったデータから順次反映されます。
* インストールから5日後に、インストール後2日間の指標の集計が完了します*。
* インストールから7日後に、インストール後7日間の指標の集計が完了します。ただし、インストールから15日後までは、モデルによって値が調整される場合があります。

データが集計途中となる理由：

* 集計対象期間が経過していない：インストール日からの経過日数が分析対象の日数に満たない場合、データはまだ蓄積中で、すべて揃っていません。
* SKANの遅延：SKANデータは、ランダムな遅延を伴って到着します。たとえば、インストール後の最初の2日間のアクティビティは、インストールから最大96時間（4日）後に届く場合があります。
* 推定データの生成タイミング：インストール後2日間を超える期間のSKANデータは、モデルによって推定されます。モデルによる最初の推定値は、インストールから7日後に生成されます。それまでの期間（インストールから2～7日後）は、AppsFlyerの従来のアトリビューション手法によるデータは利用できますが、SKANの推定データはまだ利用できません。

例（インストール日が1月1日の場合）：

* 1月2日時点：SKANデータはまだ届いていません。インストール後2日間のデータと7日間のデータは同じ値になります。どちらも集計途中で、AppsFlyerの従来のアトリビューション手法によるデータのみで構成されます。
* 1月3日時点：SKANデータの一部が届いています。インストール後2日間のデータは引き続き集計途中ですが、SKANデータの一部も含まれるようになります。インストール後7日間のデータには、SKANの推定データはまだ含まれません。最初の推定値が利用可能になるのは、インストールから7日後です。そのため、インストールから2～7日後の間は、7日間の指標が2日間の指標を下回る場合があります。
* 1月6日時点：最大の遅延が発生したポストバックも含め、インストール後の最初の2日間のSKANデータがすべて届いています。インストール後2日間の指標の集計は完了しています。この時点では、インストール後7日間の指標の集計はまだ完了していません。
* 1月8日時点：インストール後7日間のSKAN推定データの集計が完了します。モデルによる値の調整は、1月16日まで続きます。

</Accordion>

<div id="directory-structure" />

## ディレクトリ構成

<div id="report-folder-hierarchy" />

<Accordion title="レポートフォルダの階層">

* 最上位のフォルダは、レポートの種類ごとに分かれています。設定される値は、ssot\_unified、ssot\_retargeting、ssot\_user\_acquisitionです。
* 各フォルダ内のサブフォルダは、インストール日ごとに分かれています。

**バージョン管理**

* 各インストール日のフォルダには、日々作成される複数のバージョンが含まれます。
* 各バージョンには、そのインストール日の最新の累積データが反映されます。
* レポートには、対象のインストール日について利用可能なすべてのデータが含まれます。たとえば、4月18日時点の各インストール日の最新バージョンには、4月18日のその時点までに利用可能になったすべてのデータが含まれます。
* ヒント：正確なデータを使用するため、常に利用可能な最新バージョンのレポートを処理してください。

インストール日ごとのバージョン数は、最大15です。 15日後には、すべての指標の集計が完了し、値が確定します。<Anchor target="_blank" href="/marketers/ja/docs/single-source-of-truth-ssot-data-locker-report-for-marketers#partial-data">詳細はこちら</Anchor>。

</Accordion>

<div id="directory-and-filename-structure" />

<Accordion title="ディレクトリとファイル名の構成">

レポートへのパスは、次の形式です。

`<bucket-name>`/t=`<ssot_unified OR ssot_retargeting OR ssot_user_acquisition>`/install\_date=`<yyyy-mm-dd>`/version=`<unix timestamp>`/`<parquet file number>`

広告主のバケット内のフォルダ階層の例：

```
bucket
|
└── t=ssot_unified
    |
    ├── install_date=2024-05-05
    |   |
    |   └── version=1714890235
    |   |    |
    |   |    ├── part-00000-4762858-d62a-446e-b499-dd05f2d5434d-c000.csv.gz
    |   |    |
    |   |    ├── part-00001-4762858-d62a-446e-b499-dd05f2d5434d-c000.csv.gz
    |   |    │
    |   |    └── part-00002-4762858-d62a-446e-b499-dd05f2d5434d-c000.csv.gz
    |   |
    |   |
    |   └── version=1714890286
    |        |
    |        ├── part-00000-1d295376-d024-4321-8d34-1fbb37cbb58d-c000.csv.gz
    |        |
    |        ├── part-00001-1d295376-d024-4321-8d34-1fbb37cbb58d-c000.csv.gz
    |        │
    |        └── part-00002-1d295376-d024-4321-8d34-1fbb37cbb58d-c000.csv.gz
    |   |
    .   . 
    .   .
```

各項目の意味：

* t：レポートのトピック（種類）。
* install\_date：アプリのインストール日。インストール後のアクティビティは、ユーザーが行動した日ではなく、アプリをダウンロードしたインストール日に基づいて表示されます。
* version：バージョンが作成された時刻を示すUNIXタイムスタンプ。

</Accordion>

<div id="bi-developer-considerations" />

## BI開発者向けの注意事項

**レポートに含まれるデータの範囲：**

レポートには、ユーザー獲得のインストール、リターゲティングのリアトリビューション（SKANでは再ダウンロード）、リエンゲージメントと、それぞれに関連するアプリ内イベントのデータが含まれます。

<div id="loading-reports" />

<Accordion title="レポートの取り込み">

統合、ユーザー獲得、リターゲティングの各レポートは、個別に、またはまとめてBIシステムに取り込めます。まとめて取り込み、表示するデータを自分で絞り込む場合は、以下の条件を使用します。

* 統合レポート：is\_primary\_attributionフィールドがtrueまたはnullのレコード。
* ユーザー獲得レポート：conversion\_type=Install。
* リターゲティングレポート：conversion\_typeがre-engagementまたはre-attributionのレコード。
* 統合ビュー：データの取り込みに統合ビューを使用する場合、以下の条件でキャンペーンの種類ごとにデータを分けられます。

* conversion\_typeがinstall、re-engagement、re-attribution（SKANでは再ダウンロード）のいずれかであるレコードを使用します。
* 詳細は、「リターゲティングイベントのダブルアトリビューション」を参照してください。

</Accordion>

<div id="days-postattribution" />

<Accordion title="アトリビューション後の経過日数">

<div id="important" />

> 🚧 **重要**
>
> レポートのdays\_post\_attributionディメンションは、収益とユニークユーザーのデータが、インストール後何日間の実績を表すかを示します。

* アトリビューション（インストール、リエンゲージメントなど）の場合、値は0です。
* 収益とアプリ内イベントのデータは、あらかじめ定義されたコホートに分類されます。現在の対象は、インストール後「2」日間と「7」日間のみです。

<strong>アプリ内イベントと収益を正確に分析するには、days\_post\_attributionディメンションでデータを絞り込んでください。</strong>以下のクエリ例を参照してください。

よくある誤りは、特定のディメンションの組み合わせについて、収益列の値を単純に合計してしまうことです。この方法では、一部の収益がdays\_post\_install=2とdays\_post\_install=7で二重に集計されるため、正しい値を得られません。特定のアプリ内イベントのユニークユーザー数を分析する場合も、同様の点に注意が必要です。

</Accordion>

<div id="considerations" />

<Accordion title="注意事項">

**分析時は、以下の点を確認してください。**

* 最新バージョンの使用：各インストール日の最新バージョンを必ずクエリの対象にし、最新かつ正確なデータで分析してください。
* 収益の換算：米ドルでの収益は、イベント発生日の為替レートで換算されます。
* アトリビューションの分析：event\_name=af\_conversionのレコードは、アトリビューション（インストール、リアトリビューション［SKANでは再ダウンロード］、リエンゲージメント）を表します。アトリビューション数はユニークユーザー数の指標に表示され、これらのレコードの収益指標は空欄になります。 days\_post\_attributionの値は0です。
* 管理画面との比較：管理画面のインストール列には再ダウンロードとインストールの両方が含まれるため、比較する際は、両方のコンバージョンタイプを合計してください。
* アプリ内イベントの分析：event\_nameがaf\_conversion以外のレコードは、アプリ内イベントを表します。イベントを実行したユニークユーザー数はユニークユーザー数の指標に、そのイベントから発生した収益は収益指標に表示されます。
* コンバージョンタイプ：このディメンションで、ユーザー獲得とリターゲティングのコンバージョンを区別します。 SKANデータでは、さらにインストールと再ダウンロードを区別できます。 SSOT管理画面と比較する際は、どちらもインストールとして扱われます。
* 広告収益イベント：データが利用可能な場合に含まれます。
* データの分割：すべてのアプリのデータが1つのファイルで提供されます。 App IDフィールドでアプリごとにデータを分けるか、Data Lockerでアプリごとに分割する設定を使用してください。

</Accordion>

<div id="example-use-cases" />

<Accordion title="活用例">

以下は、BI開発者がData Locker経由で取得したデータを活用する、代表的な実用例です。各例には、SQL文とExcelでの表示例を掲載しています。

<div id="calculating-total-attributions-per-campaign" />

<Accordion title="キャンペーンごとの総アトリビューション数の算出">

このクエリでは、以下の処理を行います。

* キャンペーンごと・インストール日ごとに、ユニークなアトリビューション数を合計します。
* イベント名がaf\_conversionで、特定のキャンペーンID（af\_c\_id）に該当するコンバージョンに絞り込みます。

```sql
SELECT install_date, SUM(unique_users) AS total_attributions
FROM ssot_unified
WHERE event_name = 'af_conversion'
    AND af_c_id = '4475903638579'  -- Change to your specific campaign
    AND app_id = 'YOUR_APP'
GROUP BY install_date;
```

</Accordion>

<div id="calculating-conversions-installs-redownloads-to-compare-to-the-installs-in-the-dashboard-per-unique-campaign" />

<Accordion title="管理画面のインストール数と比較するための、キャンペーンごとのコンバージョン数（インストールと再ダウンロード）の算出">

このクエリでは、以下の処理を行います。

* キャンペーンとインストール日ごとに、新規インストールと再ダウンロードを区別してコンバージョン数を集計します。
* installとre-downloadの両方を合算する、管理画面のインストール指標と比較します。

```sql
SELECT install_date, conversion_type, SUM(unique_users) AS total_conversions
FROM ssot_unified
WHERE event_name = 'af_conversion'
    AND af_c_id = '4475903638579'  -- Change to your specific campaign
    AND conversion_type IN ('install', 're-download')    
-- The dashboard sums both under the install field
    AND app_id = 'YOUR_APP'
GROUP BY install_date, conversion_type;
```

</Accordion>

<div id="calculating-retargeting-conversions-per-geo" />

<Accordion title="地域ごとのリターゲティングコンバージョン数の算出">

このクエリでは、以下の処理を行います。

* リターゲティングキャンペーンによるコンバージョン数を、地域別に集計します。
* 対象とするコンバージョンタイプは、re-attributionとre-engagementです。

```sql
SELECT install_date, conversion_type, geo, SUM(unique_users) AS total_conversions
FROM ssot_unified
WHERE event_name = 'af_conversion'
    AND conversion_type IN ('re-attribution', 're-engagement')    
-- Both types are relevant for re-targeting
    AND app_id = 'YOUR_APP'
GROUP BY install_date, conversion_type, geo;
```

</Accordion>

<div id="calculating-installs-by-attribution-method-per-media-source" />

<Accordion title="媒体ごと・アトリビューション手法ごとのインストール数の算出">

このクエリでは、以下の処理を行います。

* インストール数をアトリビューション手法別（SKAN、AppsFlyerの手法、オーガニック）に集計し、媒体別に表示します。
* af\_conversionイベントのうち、コンバージョンタイプがinstallのレコードに絞り込みます。

```sql
SELECT install_date, attribution_method, media_source, SUM(unique_users)   
AS total_installs
FROM ssot_unified
WHERE event_name = 'af_conversion'
    AND conversion_type = 'install'
    AND app_id = 'YOUR_APP'
GROUP BY install_date, attribution_method, media_source;
```

</Accordion>

<div id="calculating-cumulative-revenue-of-7-days-postinstall-for-facebook-per-adset" />

<Accordion title="Facebookの広告セットごとの、インストール後7日間の累積収益の算出">

このクエリでは、Facebookで配信された広告について、インストール後7日間の累積収益を算出します。

```sql
SELECT install_date,
       af_adset,
       SUM(revenue_usd) AS total_revenue_day_7
FROM ssot_unified
WHERE media_source = 'facebook'
    AND days_post_attribution = 7  -- Choose a specific post-install period (cohort)
    AND app_id = 'YOUR_APP'
GROUP BY install_date, af_adset;
```

</Accordion>

<div id="calculating-cumulative-revenue-for-selected-postinstall-periods" />

<Accordion title="指定したインストール後の期間における累積収益の算出">

このクエリでは、以下の処理を行います。

* インストール後の複数の対象期間について累積収益を計算し、2日間と7日間の合計をそれぞれ算出します。
* 直近7日間のインストールを分析する場合、インストール後7日間のデータはまだ揃っていない可能性があるため、注意してください。<Anchor target="_blank" href="/marketers/ja/docs/single-source-of-truth-ssot-data-locker-report-for-marketers#partial-data">詳細はこちら</Anchor>

```sql
SELECT install_date,
       SUM(IF(days_post_attribution = 2, revenue_usd, 0)) AS total_revenue_day2,
       SUM(IF(days_post_attribution = 7, revenue_usd, 0)) AS total_revenue_day7
FROM ssot_unified
WHERE app_id = 'YOUR_APP'
GROUP BY install_date;
```

</Accordion>

<div id="calculating-revenue-from-a-specific-inapp-event-purchase-per-media-source" />

<Accordion title="媒体ごとの、特定のアプリ内イベント（購入）による収益の算出">

このクエリでは、以下の処理を行います。

* af\_purchaseなどの特定のアプリ内イベントから発生した収益を、媒体別に合計します。
* データが重複集計されないよう、インストール後の対象日数で絞り込みます。

```sql
SELECT install_date, media_source, SUM(revenue_usd) AS total_purchase_revenue
FROM ssot_unified
WHERE event_name = 'af_purchase'  -- Change to your specific event
    AND days_post_attribution = 7  -- Choose a specific post-install period (cohort)
    AND app_id = 'YOUR_APP'
GROUP BY install_date, media_source;
```

</Accordion>

<div id="calculating-inapp-event-conversion-rate-for-2-days-postinstalls" />

<Accordion title="インストール後2日間のアプリ内イベントのコンバージョン率の算出">

このクエリでは、af\_complete\_tutorialなどの特定のアプリ内イベントのコンバージョン率を、全インストール数に対して算出します。

```sql
SELECT install_date,
  SUM(IF(days_post_attribution = 2 AND   
event_name = 'af_complete_tutorial', unique_users, 0)) 
  / SUM(IF(event_name = 'af_conversion', unique_users, 0))   
AS conversion_rate_day2_af_tutorial_conversion
FROM ssot_unified
WHERE conversion_type = 'install'    
-- Choose the conversion types for the sample group you want to measure
    AND app_id = 'YOUR_APP'
GROUP BY install_date;
```

</Accordion>

<div id="calculating-arpu-for-7-days-and-2-days-postinstall-per-campaign-id" />

<Accordion title="キャンペーンIDごとの、インストール後7日間と2日間のARPUの算出">

このクエリでは、以下の処理を行います。

* キャンペーン別に、インストール後2日間と7日間のユーザーあたり平均収益（ARPU）を算出します。
* 直近7日間のインストールを分析する場合、インストール後7日間のデータはまだ揃っていない可能性があるため、注意してください。<Anchor target="_blank" href="/marketers/ja/docs/single-source-of-truth-ssot-data-locker-report-for-marketers#partial-data">詳細はこちら</Anchor>

```sql
SELECT install_date,
       af_c_id,
       SUM(IF(days_post_attribution = 2, revenue_usd, 0)) 
       / SUM(IF(event_name = 'af_conversion', unique_users, 0)) AS ARPU_day2,
       SUM(IF(days_post_attribution = 7, revenue_usd, 0)) 
       / SUM(IF(event_name = 'af_conversion', unique_users, 0)) AS ARPU_day7
FROM ssot_unified
WHERE conversion_type = 'install'  
       -- Choose the conversion types for the sample group you want to measure
    AND app_id = 'YOUR_APP'
GROUP BY install_date, af_c_id;
```

</Accordion>

<div id="calculating-amount-of-duplicates-per-media-source-in-this-query" />

<Accordion title="媒体ごとの重複アトリビューション数の算出">

このクエリでは、媒体とインストール日ごとに、ユーザーのアトリビューションが重複した数を合計し、重複が多い可能性のある媒体を把握します。

```sql
SELECT install_date, media_source, SUM(skan_duplicates)
FROM ssot_unified
WHERE app_id = 'YOUR_APP'
    AND event_name = 'af_conversion'
GROUP BY install_date, media_source;
```

```sql
SELECT install_date, media_source, SUM(skan_duplicates)
FROM ssot_unified
WHERE app_id = 'YOUR_APP'
GROUP BY install_date, media_source;
```

</Accordion>

</Accordion>

<div id="traits-and-limitations" />

<Accordion title="仕様と制限事項">

| 項目 | 説明 |
| --- | --- |
| インストール日ごとのレポートの提供条件 | 対象日の終了時点でSSOTが有効になっていた場合にのみ、そのインストール日のSSOTレポートが提供されます。 |
| インストール後2日間の指標 | <ul><li>Conversion StudioでSKAN 4を使用している場合：インストール後2日間のデータです。</li><li>Conversion StudioでSKAN 3を使用している場合：設定したSKANアクティビティ期間に基づくデータです。<br />例：アクティビティ期間が24時間の場合、その期間内に発生したイベントは、Day X+1に発生したものであっても集計されます。</li></ul> |
| アプリ内イベントの提供範囲 | Window 1の期間中に発生したイベントのみが対象です。 |
| SKANの再ダウンロードの内訳 | 利用可能。 SSOT管理画面ではこの内訳は提供されず、インストールと再ダウンロードの両方がインストール指標に含まれます。 |
| SKAN Conversion Studioの設定変更 | SKAN Conversion Studioの設定を変更すると、変更前のスキーマでエンコードされたインストールのポストバックが引き続き届くため、約96時間はSSOTデータの精度に影響する可能性があります。 |
| タイムゾーン | アプリごとのタイムゾーンには対応していません。 |
| オーガニックデータ | <ul><li>インストール後7日間の指標を利用できます。</li></ul> |
| コンバージョン（インストール、リアトリビューション、リエンゲージメント）後の経過日数別データ | コンバージョン後7日間までに制限されます。 |
| 運用媒体の開示設定 | 対応 |
| キャンペーン名の変更 | 非対応。キャンペーン名を変更した場合、グループ化や絞り込みにはキャンペーンIDを使用してください。 |
| アドネットワーク | <ul><li>以下の条件を満たす場合、SSOT Data Lockerレポートにアクセスし、自社媒体がアトリビューション先となるデータを確認できます。<ul><li>広告主がConversion StudioでSSOTを有効にしている。</li><li>アドネットワークがSKANキャンペーンを実施している。</li><li>広告主から、集計データへのアクセスに必要な[権限](/docs/single-source-of-truth-ssot-data-locker-report-for-ad-networks#permissions)を付与されている。</li></ul></li></ul> |
| 代理店のアクセス | 利用不可。代理店ユーザーは、SSOT管理画面でSSOTデータを確認できます。 |
| D7指標 | <ul><li>オーガニック流入のD7指標は、2025年2月16日から利用可能です。</li><li>以下の場合、D7指標が表示されないか、D2指標を下回ることがあります。<ul><li>対象期間に、まだ8日が経過していない日付が含まれている。</li><li>推定データが利用できない（例：収益データの蓄積期間が14日未満）。<Anchor target="_blank" href="/marketers/ja/docs/skan-modeled-data#revenue-ltv">詳細はこちら</Anchor>。</li><li>過去14日間にSKAN Conversion Studioの設定を変更している。</li><li>特定の日付のインストール数が10件未満である。</li></ul></li></ul> |
| あらかじめ定義されたイベント名 | af\_conversionはさまざまなコンバージョンタイプを示すために使用されます。そのため、アプリ独自のイベントにaf\_conversionという名前を付けている場合、そのイベント名はaf\_conversion\_eventに変更されます。 |
| 現地通貨での収益の差異 | SSOT管理画面とSSOT Data Lockerレポートの計算は同時に行われないため、管理画面の現地通貨での収益と、レポートで選択した通貨での収益を比較すると、わずかな差異が生じる場合があります。これは、データの計算時点が異なることで、使用される為替レートにわずかな差が生じるためです。 |
| 集計途中のSKAN D7データ | SKANのD7データはモデルによって推定され、初回版はインストールから7日後に利用可能になります。そのため、直近7日以内の日付についてD7指標を分析すると、データは集計途中の状態となります。アトリビューション手法がSKANのレコードでは、D7指標がD2指標を下回ります。 |
| D7収益とアプリ内イベント指標の粒度の制限 | インストール後7日間の収益と、イベントを実行したユニークユーザー数の指標は、広告セット、広告、コンバージョンタイプ単位では利用できません。通常、SKANではこの粒度のデータを利用できないため、モデルでもこれらのディメンションは考慮されません。 |
| 広告収益データの反映までの時間 | 広告収益データには、1日の遅延があります。<br /><br />たとえば、7月3日の朝に作成されたレポートには、7月1日までの広告収益データが含まれます。 |

</Accordion>

<div data-zendesk-anchors="h_01J455DHWAB1J9611A4KA40PZM=%E6%B3%A8%E6%84%8F ssot-reports-in-data-locker=data-locker%E3%81%A8%E3%81%AF h_01J454K90GWKME8F4JCDQKM3CK=data-locker%E3%81%A8%E3%81%AF what-is-single-source-of-truth-ssot=ssotsingle-source-of-truth%E3%81%A8%E3%81%AF h_01J454K90GRCFR3PSAQRTX98B4=ssotsingle-source-of-truth%E3%81%A8%E3%81%AF benefits-of-ssot-reports-in-data-locker=data-locker%E3%81%A7ssot%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%82%92%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E3%83%A1%E3%83%AA%E3%83%83%E3%83%88 h_01J454PANH9J6ZZ069RS6FVWZM=data-locker%E3%81%A7ssot%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%82%92%E5%88%A9%E7%94%A8%E3%81%99%E3%82%8B%E3%83%A1%E3%83%AA%E3%83%83%E3%83%88 h_01J46C54ZB4YYTZ6CDHHC0EC8P=setting-up-data-locker h_01J455Q07J5XPYEBVP3BZ1FMVH=permissions h_01J29BTC9CESJF592P616WMK46=ssot-report-facts report-structure::673746b9=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E6%A7%8B%E6%88%90 h_01J29CQ5K4JBEP4X8YQ0V32WYR=%E3%83%AC%E3%83%9D%E3%83%BC%E3%83%88%E3%81%AE%E6%A7%8B%E6%88%90 h_01J29CHBX2QNFTAQSA1W01PFH0=field-formats h_01J29BTC9CJ8GZDDCHK9NBZ4YX=dimensions h_01J29BTC9C86YMVEY17QQZNZCV=metrics h_01J29BTC9CH3DAA7ZRHG8C04MF=modeled-data h_01J29M72WAPH3KEW9N60JHTT3W=partial-data directory-structure=%E3%83%87%E3%82%A3%E3%83%AC%E3%82%AF%E3%83%88%E3%83%AA%E6%A7%8B%E6%88%90 h_01J29MB7B7Q3PJ9YWFQESWN0KD=%E3%83%87%E3%82%A3%E3%83%AC%E3%82%AF%E3%83%88%E3%83%AA%E6%A7%8B%E6%88%90 h_01J29MCSH4V41CPB7ZG41751QW=report-folder-hierarchy h_01J29MCSH40ATHNAJMY8KR7ANZ=directory-and-filename-structure bi-developer-considerations=bi%E9%96%8B%E7%99%BA%E8%80%85%E5%90%91%E3%81%91%E3%81%AE%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A0%85 h_01J29MS6XV7XYTA9Q81454WEQN=bi%E9%96%8B%E7%99%BA%E8%80%85%E5%90%91%E3%81%91%E3%81%AE%E6%B3%A8%E6%84%8F%E4%BA%8B%E9%A0%85 h_01J2F4HG8YHDGYFKHBBC5KSN2G=loading-reports h_01J2F4HG8YKNEVGEWTR91ADSDS=days-postattribution h_01J3YT1X908JVMDXKRQBCRD1JR=%E9%87%8D%E8%A6%81 h_01J2F4HG8YAAE0E04Y6Q9Z62NZ=considerations h_01J3A82HZF14CCS027FE991M0T=example-use-cases h_01J3A883DQFQE0WTTY4FMX3AQ4=calculating-total-attributions-per-campaign h_01J3A883DQ82K71XY408M2BW0B=calculating-conversions-installs-redownloads-to-compare-to-the-installs-in-the-dashboard-per-unique-campaign h_01J3A883DQ5QAVH6AX7CGCBSWG=calculating-retargeting-conversions-per-geo h_01J3A883DQE25X31SPPF166BRH=calculating-installs-by-attribution-method-per-media-source h_01J3A883DQ8QVR8WKPPX1QF414=calculating-cumulative-revenue-of-7-days-postinstall-for-facebook-per-adset h_01J3A883DQ51T3Z6H239P5JDJ1=calculating-cumulative-revenue-for-selected-postinstall-periods h_01J3A883DQXRCQ4NWY0BCX886E=calculating-revenue-from-a-specific-inapp-event-purchase-per-media-source h_01J3A883DQRR62BWQ6JBTZ7238=calculating-inapp-event-conversion-rate-for-2-days-postinstalls h_01J3A883DRPEVDQCWKCT9M3EC1=calculating-arpu-for-7-days-and-2-days-postinstall-per-campaign-id h_01J3A883DRRZ9Y8F3KNAAPZT2S=calculating-amount-of-duplicates-per-media-source-in-this-query h_01J29MV69M667QDHMS5WGYKPCZ=traits-and-limitations" />
