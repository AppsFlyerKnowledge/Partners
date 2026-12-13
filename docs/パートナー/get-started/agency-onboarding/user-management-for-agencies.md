---
title: 代理店のユーザー管理
metadata:
  keywords:
    - Agencies
    - Partners
    - Platform essentials
x-zendesk:
  category: Partners
  category_id: 6550456653457
  content_tags:
    - pm-roy-negri
    - Platform essentials
    - Agencies
  created_at: '2021-12-19T11:18:09Z'
  edited_at: '2026-11-12T12:07:31Z'
  id: 4414231896337
  locale: ja
  section: Agency onboarding
  section_id: 6551110223889
  url: https://support.appsflyer.com/hc/ja/articles/4414231896337
---
> **概要：** 代理店アカウントのAppsFlyerユーザーを作成・管理し、機能やアプリへのアクセス権限を付与します。

<div id="user-roles-and-access-permissions" />

## ユーザーのロールとアクセス権限

AppsFlyerアカウントには複数のユーザーを登録でき、ユーザーごとに権限を管理できます。各ユーザーの権限は、主に以下の2つの観点で定義されます。

* **ロール**：機能へのアクセスや操作を行う権限
* 現在登録されているアプリと、今後追加されるアプリへの**アクセス権限**

この2つの権限は、それぞれ独立して設定します。つまり、幅広い機能を利用できる**ロール**を割り当てながら、それらの機能を利用できる**アプリ**は一部に限定する、といった設定が可能です。

唯一の例外は、後述する[管理者ロール](/docs/user-management-for-agencies#特別な権限を持つ管理者ロール)です。このロールは、すべての機能とアプリにアクセスできます。

<div id="predefined-roles" />

### 定義済みロール

<div id="predefined-roles-hash" />

#### 定義済みロール

代理店アカウントの各AppsFlyerユーザーには、以下の4つの定義済みロールのいずれかを割り当てます。

* 管理者
* チームマネージャー
* マーケティング
* コントリビューター

各ロールには、アクセスできるAppsFlyerの機能と、実行できる操作が定められています。ロールごとに利用できる機能の一覧は、［**ユーザー管理**］ページの［[ロール](/docs/user-management-for-agencies#ロールタブ)］タブで確認できます。

原則として、すべてのロールはあらかじめ定義されています。ロールごとに利用できる機能は固定されており、機能を個別に組み合わせることはできません。ただし、ロールを変更すれば、ユーザーが利用できる機能をいつでも変更できます。後述する[アカウント所有者](/docs/user-management-for-agencies#アカウント所有者)は例外です。

<div id="example" />

> 📄 **例**
>
> Bill Batesに［**チームマネージャー**］ロールを割り当てたとします。このロールでは、Billは［**アプリ設定**］を管理できますが、［**監査ログ**］にはアクセスできません。
>
> **質問：** Billのロールをチームマネージャーのままにして、監査ログへのアクセス権限を追加できますか？また、アプリ設定を管理する権限を外すことはできますか？
>
> **回答：** できません。 Billのロールがチームマネージャーである限り、監査ログへのアクセス権限を追加することはできません。アプリ設定を管理する権限を外すこともできません。別のロールを割り当てれば、利用できる機能は、そのロールに定められたものに変わります。

<div id="temp-rolesan-exception-to-the-rule" />

### 例外となる移行用ロール（Temp role）

以前のユーザー管理システムを利用していたAppsFlyerアカウントでは、全ユーザーが利用できる機能を維持したまま新システムに移行されました。旧システムで選べたアカウントの種類は、管理者とチームメンバーのみでした。そのため、これらのユーザーの多くには、現在のシステムで**移行用ロール**が割り当てられています。

詳しくは、[移行用ロールの管理](/docs/user-management-for-agencies#managing-temp-roles)をご覧ください。

<div id="admina-special-role" />

### 特別な権限を持つ管理者ロール

AppsFlyerアカウントには、必ず管理者が1人以上必要です。**複数の管理者**を設定することもできます。管理者ロールには、以下の特性があります。

* 管理者ロールは、以下を含むアカウントの**すべて**の機能やデータにアクセスできます。
  * すべての機能と操作
  * 現在登録されているすべてのアプリと、今後追加されるすべてのアプリ
  * すべてのメディアソースと地域管理者ロールに付与される全面的なアクセス権限は、変更・制限できません。

  <div id="account-owner-hash" />

  #### アカウント所有者
* アカウントの開設時に作成されたユーザー（**アカウント所有者**）には、デフォルトで管理者ロールが割り当てられます。
  * アカウント所有者は、［[**ユーザー管理**](/docs/user-management-for-agencies#ユーザー管理ページ)］ページから削除したり、管理者以外のロールに変更したり、その他の編集を行ったりすることはできません。アカウント所有者のメールアドレスも変更できません。
    * アカウント所有者の変更が必要な場合は、[後述の手順](/docs/user-management-for-agencies#changing-the-account-owner)に従ってください。
  * アカウント開設当初は、ユーザー管理権限を持つ別のユーザーを作成するまで、アカウント所有者がユーザーの追加を行います。
* <Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">APIトークンとS2Sトークンを管理</Anchor>できるのは、管理者ロールのユーザーのみです。
* アカウント所有者以外の管理者は、ユーザー管理ページから別のロールに変更したり、AppsFlyerアカウントから削除したり**できます**。

<div id="user-management-page" />

## ユーザー管理ページ

**ユーザー管理ページにアクセスする手順：**

1. 上部メニューバーで、アカウントメニュー（メールアドレスのドロップダウン）をクリックして開きます。
2. ［**ユーザー管理**］を選択します。

<div id="users-tab" />

### ［ユーザー］タブ

［**ユーザー**］タブには、アカウント内の全ユーザーが表形式で表示されます。このタブから、ユーザーの作成・管理・削除を行います。

* ［**ユーザー**］列の見出しをクリックすると、アルファベットの昇順・降順で並べ替えられます。
* 検索ボックスで特定のユーザーを検索して表示できます。
* フィルターアイコンをクリックします。 <Image alt="filter_icon.png" src="https://files.readme.io/1ceaac3efead3a218909988be1d50a2f0af93b07360f7197cd398b11d661992b-16162502598417.png" width="25px" /> このアイコンは［**ロール**］列の見出しにあり、ユーザーをロール別に絞り込めます。移行用ロールも対象です。
  * 絞り込みを解除するには、フィルターのドロップダウンリストで［**なし**］を選択します。
* チェックボックスでユーザーを選択すると、[複数のユーザーを一括編集](/docs/user-management-for-agencies#複数ユーザーの一括編集)できます。

<div id="roles-tab" />

### ［ロール］タブ

［**ロール**］タブには、以下を含む、アカウント内で定義されたすべてのロールが表示されます。

* 4つの[定義済みロール](#定義済みロール)
* 現在ユーザーに割り当てられている[移行用ロール](/docs/user-management-for-agencies#例外となる移行用ロールtemp-role)

左側のパネルでロール名をクリックすると、以下を確認できます。

* そのロールで利用できる機能の詳細
* そのロールが現在割り当てられているユーザー数（画面右上に表示）
  * ユーザーアイコン<Image alt="user_icon.png" src="https://files.readme.io/afd47a11e82e0cfac3240fe39582bd141639465952f6eef76bcf1f6e7532d6a9-16162513473937.png" width="21px" />にカーソルを合わせると、先頭の20人のユーザーが一覧表示されます。

<div id="creating-a-user" />

## ユーザーの作成

**新しいユーザーを作成する手順：**

1. ［**ユーザー**］タブで、［**新規ユーザー**］ボタンをクリックします。
2. ユーザーの名前を入力します（必須）。
   * 文字、数字、スペース、ピリオド（.）、ハイフン（-）、アンダースコア（\_）、一重引用符（'）、二重引用符（"）を使用できます。
   * その他の特殊文字は使用できません。
3. ユーザーのメールアドレスを入力します（必須）。
   * 文字、数字、アポストロフィ（'）、アンパサンド（&）、ドル記号（$）、ハッシュ記号（#）、ハイフン（-）、アンダースコア（\_）、ピリオド（.）を使用できます。
   * 連続する2つのピリオド（..）や、その他の特殊文字は使用できません。
   * 末尾は有効なメールドメインである必要があります。

   <div id="important" />

   > 🚧 **重要！**
   >
   > AppsFlyerでは、ユーザーの識別にメールアドレスを使用します。そのため、以下の点に注意してください。
   >
   > * メールアドレスを変更するには、ユーザーを削除して作成し直す必要があります。
   > * 実際にメールを受信できる、有効なメールアドレスが必要です。
   > * いずれのAppsFlyerアカウントでも、他のユーザーに使用されていないメールアドレスである必要があります。
   >   * 自社または別のアカウントですでに使用されているメールアドレスを入力すると、「*Can't create this user（このユーザーを作成できません）*」と表示されます。 [後述のトラブルシューティングの手順](/docs/user-management-for-agencies#troubleshooting-can-t-create-this-user)に従って、この問題を解決してください。

4. ユーザーの部署を選択します（任意）。
5. ユーザーのロールを選択します（必須）。
6. ユーザーがアクセスできるアプリを選択します。
   * デフォルトでは、アカウントに現在登録されているすべてのアプリと、今後追加されるすべてのアプリにアクセスできます。変更する場合は、チェックボックスでアプリの選択・解除を行います。
   * 今後追加されるすべてのアプリへのアクセスを許可できるのは、現在登録されているすべてのアプリにアクセスできるユーザーのみです。
7. ［**保存**］をクリックして、ユーザーを作成します。

   * ユーザーに、アカウントを有効化するための招待メールが送信されます。

   <div id="account-activation-hash" />

   #### アカウントの有効化

   * 作成したユーザーが一覧に表示されます。封筒アイコン![pending_invitation_icon.png](https://files.readme.io/68ac08ab6e52191a592350f82996f7ade9d181773d0bdbc6e2cb60315b60a8f2-16162502609553.png)は、招待メールが送信済みで、アカウントの有効化を待っていることを示します。ユーザーがアカウントを有効化すると、封筒アイコンは表示されなくなります。
   * ユーザーに送信される有効化リンクの有効期間は48時間です。招待メールが届かない場合や、リンクの有効期限が切れた場合は、[招待メールを再送信](/docs/user-management-for-agencies#resending-a-user-invitation)できます。

<div id="editing-users" />

## ユーザーの編集

ユーザーは、1人ずつ、または複数人をまとめて編集できます。

<div id="individual-editing" />

### 個別編集

**ユーザーを個別に編集する手順：**

1. ［**ユーザー**］タブで、対象ユーザーの行の右端にある［**操作**］<Image alt="actions_icon.png" src="https://files.readme.io/24ad987d1e77d9dfa8559a370733a7b62a6d86954ec1d552eac9c406445ed927-16162502616593.png" width="25px" />ボタンをクリックします。
2. メニューから［**編集**］を選択します。
3. 必要に応じて、ユーザーの設定を編集します。
4. メールアドレス以外の設定は、すべて編集できます。
5. ［**保存**］をクリックします。

<div id="multi-user-editing" />

### 複数ユーザーの一括編集

一括編集を利用すると、複数のユーザーのアカウント権限を一度に効率よく変更できます。［**ユーザー**］タブの検索や絞り込みと組み合わせると、多数のユーザーを管理する際に便利です。

<div id="note" />

> 📘 **注意**
>
> 一括編集では、ユーザーの削除や管理者ロールの割り当てはできません。

**複数のユーザーを編集する手順：**

1. ［**ユーザー**］タブで、編集するユーザーのチェックボックスを選択します。
   * 列見出しのチェックボックスを選択すると、表示されているすべてのユーザーを選択できます。
   * 現在選択されているユーザー数が、検索ボックスの右側に表示されます。[アカウント所有者](/docs/user-management-for-agencies#アカウント所有者)は選択できず、選択中のユーザー数にも含まれません。
2. 表の右上に［**ロール**］ボタンと［**アプリ**］ボタンが表示されます。
   * 選択したユーザーのうち1人でも今後追加されるアプリへのアクセス権限を持っている場合、［**アプリ**］ボタンは利用できません。後述する[移行用ロールの制限事項](/docs/user-management-for-agencies#移行用ロールの制限事項)をご覧ください。
3. 変更する権限に対応するボタンをクリックします。
4. 表示されたダイアログボックスやドロップダウンリストで、必要な変更を行います。
   * 変更は、選択したすべてのユーザーに適用されます。
5. 編集したユーザーは表内で強調表示され、保存後の状態で表示されます。この時点ではまだ変更は確定していません。次の手順で内容を確認し、確定またはキャンセルできます。
6. 変更内容を確認します。確定するには［**保存**］、変更を取り消すには［**キャンセル**］をクリックします。

<div id="example-1" />

> 📄 **例**
>
> * アカウントには10人のユーザーが登録されています。そのうち6人に［**マーケティング**］ロールが割り当てられています。
> * Alice、Bill、Charlieの3人が昇進したため、ロールを［**マーケティング**］から［**チームマネージャー**］に変更します。
> * AliceはAstoundingアプリを担当します。 BillはBeautifulアプリを担当します。 CharlieはCharmingアプリを担当します。
>
> **手順：**
>
> 1. ［ロール］フィルター<Image alt="filter_icon.png" src="https://files.readme.io/1ceaac3efead3a218909988be1d50a2f0af93b07360f7197cd398b11d661992b-16162502598417.png" width="25px" />を使い、［**マーケティング**］ロールのユーザーのみを表示します。
> 2. Alice、Bill、Charlieのロールを［**チームマネージャー**］に変更します。
>    * Alice、Bill、Charlieのチェックボックスを選択します。
>    * ［**ロール**］ボタンをクリックします。
>    * ドロップダウンリストから［**チームマネージャー**］を選択します。
>    * ［**保存**］をクリックして確定します。
>    * 変更を確定すると、［**ロール**］フィルターは解除され、すべてのユーザーが表に表示されます。
> 3. Alice、Bill、Charlieに、それぞれ担当するアプリへのアクセス権限を付与します。
>    * 検索ボックスでAliceを検索し、個別編集でAstoundingアプリへのアクセス権限を付与します。
>    * BillとCharlieにも同じ手順を繰り返し、それぞれBeautifulとCharmingへのアクセス権限を付与します。

<div id="deleting-users" />

## ユーザーの削除

**ユーザーを削除する手順：**

1. ［**ユーザー**］タブで、対象ユーザーの行の右端にある［**操作**］ボタン<Image alt="actions_icon.png" src="https://files.readme.io/24ad987d1e77d9dfa8559a370733a7b62a6d86954ec1d552eac9c406445ed927-16162502616593.png" width="25px" />をクリックします。
2. メニューから［**削除**］を選択します。

<div id="special-situations-and-additional-procedures" />

## 特殊なケースと追加の手順

<div id="managing-temp-roles" />

<Accordion title="移行用ロールの管理">

以前のユーザー管理システムを利用していたアカウントでは、既存ユーザーが利用できる機能を維持したまま新システムへ移行できるよう、[**移行用ロール**](/docs/user-management-for-agencies#例外となる移行用ロールtemp-role)が割り当てられました。

* 同じ機能を利用できるユーザーには、同じ移行用ロールが割り当てられました。
* [［ロール］タブ](/docs/user-management-for-agencies#ロールタブ)の機能を使って、各移行用ロールで利用できる機能と、そのロールが現在割り当てられているユーザーの一覧を確認できます。

<div id="temp-role-limitations" />

#### 移行用ロールの制限事項

移行用ロールは、以前のユーザー管理システムから円滑に移行するために設けられたものです。そのため、以下の制限があります。

* 移行用ロールを、他の新規ユーザーや既存ユーザーに割り当てることはできません。
* 移行用ロールのユーザーを別の移行用ロールに変更することはできません。ただし、アクセスできるアプリは変更できます。
  * 移行用ロールが割り当てられている間は、今後追加されるアプリへのアクセス権限を**変更できません**。
* 移行用ロールから定義済みロールに変更したユーザーは、元の移行用ロールにも、別の移行用ロールにも戻せません。
* ある移行用ロールに属する最後のユーザーがそのロールから外れると、そのロールはアカウントに表示されなくなります。

<div id="example-2" />

> 📄 **例**
>
> 以前のユーザー管理システムを利用していたアカウントを例に説明します。 DianaとEdwardは、新システムへの移行時点ですでに登録されていたユーザーです。現在、Dianaには移行用ロール1、Edwardには移行用ロール2が割り当てられています。
>
> * 新たにFionaを採用したとします。 Fionaには、4つの[定義済みロール](#定義済みロール)のいずれかを割り当てられます。ただし、移行用ロール1や移行用ロール2を割り当てることはできません。
> * Dianaを移行用ロール1から移行用ロール2に変更することはできません。ただし、4つの定義済みロールのいずれかに変更することはできます。必要に応じて、Dianaのアプリへのアクセス権限を変更することもできます。
> * Dianaを移行用ロール1からチームマネージャーに変更すると、その後で移行用ロール1に戻すことはできません。
> * Dianaが移行用ロール1の最後のユーザーだった場合、チームマネージャーに変更すると、移行用ロール1はアカウントに表示されなくなります。

</Accordion>

<div id="changing-the-account-owner" />

<Accordion title="アカウント所有者の変更">

すべての管理者がアカウント所有者と同じ権限を持つため、通常はアカウント所有者を変更する必要はありません。変更が必要な場合は、以下の手順を実行してください。

<div id="important-1" />

> 🚧 **重要！**
>
> 開始前に、以下の点を確認してください。
>
> * Pull API、Master API、GDPR APIをtoken v1で引き続き利用している場合、アカウント所有者を変更すると、これらのサービスが自動的にリセットされます。データの損失を防ぐため、**アカウント所有者を変更する前に**、<Anchor target="_blank" href="/marketers/ja/docs/bulletin-api-token-changes">これらのAPIをtoken v2で利用する方式に移行してください</Anchor>。
> * アカウント所有者の変更は、以下の手順に沿って手動で行う必要があります。［**ユーザー管理**］ページからは変更できません。

<div id="1send-your-request-via-the-chat-widget" />

#### 手順1 ｜ チャットウィジェットから変更を依頼

アカウント所有者の変更を依頼するには、<Anchor target="_blank" href="https://hq1.appsflyer.com/apps/search?openAssistant=true">こちらのリンク</Anchor>を開くか、上部メニューバーの［ヘルプ］ボタンをクリックして、チャットウィジェットを開きます。チャットに、以下の情報を入力してください。

* 変更前のアカウント所有者の氏名
* 新しいアカウント所有者の氏名、役職、メールアドレス

<div id="2next-steps" />

#### 手順2 ｜ 変更後の対応

変更が完了すると、AppsFlyerから通知メールが届きます。

* 以前のアカウント所有者が引き続きAppsFlyerアカウントを利用する場合は、その人の<Anchor target="_blank" href="/marketers/ja/docs/user-management#creating-users">ユーザーを新たに作成</Anchor>し、新しいロールを割り当ててください。
* token v2を使用するAPIは、アカウント所有者を変更しても影響を受けません。詳しくは、<Anchor target="_blank" href="/marketers/ja/docs/managing-appsflyer-tokens">トークンの管理</Anchor>をご覧ください。

</Accordion>

<div id="troubleshooting-can-t-create-this-user" />

<Accordion title="「Can't create this user」と表示される場合の対処方法">

新しいユーザーのメールアドレスを入力した際に「*Can’t create this user（このユーザーを作成できません）*」と表示される場合、通常は、そのメールアドレスが自社または別のアカウントのAppsFlyerユーザーにすでに登録されています。状況に応じて、以下の手順を実行してください。

自社アカウントに登録されているユーザーの場合：

* ユーザーがアカウントを有効化済みか確認します。有効化していない場合は、必要に応じて[招待メールを再送信](/docs/user-management-for-agencies#resending-a-user-invitation)します。
* 有効化済みの場合は、そのユーザーに、登録済みのメールアドレスで再度ログインするよう依頼します。必要に応じて、［**パスワードを忘れた場合**］の手順に従うよう案内します。

別のアカウントでそのメールアドレスを使用している場合や、どのアカウントで使用しているか不明な場合は、以下のいずれかの方法で対応します。

* 別のアカウントからユーザーを削除し、自社アカウントに追加します。この操作には、自分または対象ユーザーが、別のアカウントで必要な権限を持っている必要があります。
* または、別のメールアドレスを使って、自社アカウントに追加します。実際にメールを受信できる、有効なメールアドレスを使用してください。
* または、カスタマーサクセスマネージャー（CSM）に連絡するか、カスタマーエンゲージメントチーム（[hello@appsflyer.com](mailto:hello@appsflyer.com)）にメールでお問い合わせください。

</Accordion>

<div id="resending-a-user-invitation" />

<Accordion title="ユーザー招待の再送信">

新しいユーザーに[アカウント有効化の招待メール](/docs/user-management-for-agencies#アカウントの有効化)が届かなかった場合や、48時間以内に有効化しなかった場合は、以下の手順でメールを再送信できます。

1. ［**ユーザー**］タブで、［**操作**］ボタンをクリックします。 <Image alt="actions_icon.png" src="https://files.readme.io/24ad987d1e77d9dfa8559a370733a7b62a6d86954ec1d552eac9c406445ed927-16162502616593.png" width="25px" /> このボタンは、対象ユーザーの行の右端にあります。
   * この時点では、ユーザーにはまだ封筒アイコン![pending_invitation_icon.png](https://files.readme.io/68ac08ab6e52191a592350f82996f7ade9d181773d0bdbc6e2cb60315b60a8f2-16162502609553.png)が表示されています。これは、アカウントがまだ有効化されていないことを示します。
2. メニューから［**招待メールを再送信**］を選択します。

</Accordion>

<div id="resetting-twofactor-authentication-2fa" />

<Accordion title="ユーザーの二要素認証（2FA）のリセット">

二要素認証（2FA）を使用しているアカウントでは、ユーザーの2FAをリセットする必要が生じる場合があります。操作方法は、<Anchor target="_blank" href="/marketers/ja/docs/implementing-and-using-2fa-login#reset">こちら</Anchor>をご覧ください。

</Accordion>

<div data-zendesk-anchors="background=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E3%83%AD%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E6%A8%A9%E9%99%90 h_01HC72J0H988V27YCTWPFGF7EP=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E3%83%AD%E3%83%BC%E3%83%AB%E3%81%A8%E3%82%A2%E3%82%AF%E3%82%BB%E3%82%B9%E6%A8%A9%E9%99%90 predefined-roles=%E5%AE%9A%E7%BE%A9%E6%B8%88%E3%81%BF%E3%83%AD%E3%83%BC%E3%83%AB h_01HC72J0H98447W34RD0ND2MC0=%E5%AE%9A%E7%BE%A9%E6%B8%88%E3%81%BF%E3%83%AD%E3%83%BC%E3%83%AB predefined-roles-hash=%E5%AE%9A%E7%BE%A9%E6%B8%88%E3%81%BF%E3%83%AD%E3%83%BC%E3%83%AB-1 h_01HC72J0H9RVA83J9F5QN4YS79=%E5%AE%9A%E7%BE%A9%E6%B8%88%E3%81%BF%E3%83%AD%E3%83%BC%E3%83%AB-1 h_01HC72J0H9Y54Q2Y6AGP6H1DG0=%E4%BE%8B temp-roles%E2%80%94an-exception-to-the-rule=%E4%BE%8B%E5%A4%96%E3%81%A8%E3%81%AA%E3%82%8B%E7%A7%BB%E8%A1%8C%E7%94%A8%E3%83%AD%E3%83%BC%E3%83%ABtemp-role h_01HC72J0H9NXMKJN64C73ZXZN1=%E4%BE%8B%E5%A4%96%E3%81%A8%E3%81%AA%E3%82%8B%E7%A7%BB%E8%A1%8C%E7%94%A8%E3%83%AD%E3%83%BC%E3%83%ABtemp-role admin%E2%80%94a-special-role=%E7%89%B9%E5%88%A5%E3%81%AA%E6%A8%A9%E9%99%90%E3%82%92%E6%8C%81%E3%81%A4%E7%AE%A1%E7%90%86%E8%80%85%E3%83%AD%E3%83%BC%E3%83%AB h_01HC72J0HANGXV4GVJCQ5X2T84=%E7%89%B9%E5%88%A5%E3%81%AA%E6%A8%A9%E9%99%90%E3%82%92%E6%8C%81%E3%81%A4%E7%AE%A1%E7%90%86%E8%80%85%E3%83%AD%E3%83%BC%E3%83%AB account-owner-hash=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E6%89%80%E6%9C%89%E8%80%85 h_01HC72J0HA5RFZE1G0KNKR30KV=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E6%89%80%E6%9C%89%E8%80%85 user-management-page=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E7%AE%A1%E7%90%86%E3%83%9A%E3%83%BC%E3%82%B8 h_01HC72J0HANQ3Z6FCWXA0TF3TN=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E7%AE%A1%E7%90%86%E3%83%9A%E3%83%BC%E3%82%B8 users-tab=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%BF%E3%83%96 h_01HC72J0HAFBMYM792GXMCEY3T=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%82%BF%E3%83%96 roles-tab=%E3%83%AD%E3%83%BC%E3%83%AB%E3%82%BF%E3%83%96 h_01HC72J0HAXC2NAVQC4J2PMB0Z=%E3%83%AD%E3%83%BC%E3%83%AB%E3%82%BF%E3%83%96 creating-a-user=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E4%BD%9C%E6%88%90 h_01HC72J0HATN656W4B9DT82M60=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E4%BD%9C%E6%88%90 h_01HC72J0HAP1GDH8JKGMT6XH67=%E9%87%8D%E8%A6%81 account-activation-hash=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E6%9C%89%E5%8A%B9%E5%8C%96 h_01HC72J0HA3QJ2CH8TGEMJBY3A=%E3%82%A2%E3%82%AB%E3%82%A6%E3%83%B3%E3%83%88%E3%81%AE%E6%9C%89%E5%8A%B9%E5%8C%96 editing-users=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E7%B7%A8%E9%9B%86 h_01HC72J0HAG2XF42NSYRZDEKVN=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E7%B7%A8%E9%9B%86 individual-editing=%E5%80%8B%E5%88%A5%E7%B7%A8%E9%9B%86 h_01HC72J0HAF739MQPF482T0WVA=%E5%80%8B%E5%88%A5%E7%B7%A8%E9%9B%86 multiuser-editing=%E8%A4%87%E6%95%B0%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E4%B8%80%E6%8B%AC%E7%B7%A8%E9%9B%86 h_01HC72J0HA3BKXJCAVRQ5SJYYE=%E8%A4%87%E6%95%B0%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E4%B8%80%E6%8B%AC%E7%B7%A8%E9%9B%86 h_01HC72J0HAZM2NBXN5ZHZET4BS=%E6%B3%A8%E6%84%8F h_01HC72J0HAE70AMWSDP5BXGWK9=%E4%BE%8B-1 deleting-users=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E5%89%8A%E9%99%A4 h_01HC72J0HAQFD33VT0ARRWG0ZF=%E3%83%A6%E3%83%BC%E3%82%B6%E3%83%BC%E3%81%AE%E5%89%8A%E9%99%A4 special-situations-and-additional-procedures=%E7%89%B9%E6%AE%8A%E3%81%AA%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%A8%E8%BF%BD%E5%8A%A0%E3%81%AE%E6%89%8B%E9%A0%86 h_01HC72J0HAF5QFC5ZR7EHFMBM6=%E7%89%B9%E6%AE%8A%E3%81%AA%E3%82%B1%E3%83%BC%E3%82%B9%E3%81%A8%E8%BF%BD%E5%8A%A0%E3%81%AE%E6%89%8B%E9%A0%86 h_01HC72J0HAD8JXPPFET4N2P3EK=managing-temp-roles temp-role-limitations=%E7%A7%BB%E8%A1%8C%E7%94%A8%E3%83%AD%E3%83%BC%E3%83%AB%E3%81%AE%E5%88%B6%E9%99%90%E4%BA%8B%E9%A0%85 h_01HC72J0HA8PP79VV1F03E5AXV=%E7%A7%BB%E8%A1%8C%E7%94%A8%E3%83%AD%E3%83%BC%E3%83%AB%E3%81%AE%E5%88%B6%E9%99%90%E4%BA%8B%E9%A0%85 h_01HC72J0HAJES0N195DZ797C4V=%E4%BE%8B-2 h_01HC72J0HAVXK83AK99NQVDT8T=changing-the-account-owner h_01HC72J0HANXBK4T1SD6V2KHE4=%E9%87%8D%E8%A6%81-1 1%E2%80%93send-an-email-request=%E6%89%8B%E9%A0%861--%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E3%82%A6%E3%82%A3%E3%82%B8%E3%82%A7%E3%83%83%E3%83%88%E3%81%8B%E3%82%89%E5%A4%89%E6%9B%B4%E3%82%92%E4%BE%9D%E9%A0%BC h_01HC72J0HAJ3C8WJ767KG2307C=%E6%89%8B%E9%A0%861--%E3%83%81%E3%83%A3%E3%83%83%E3%83%88%E3%82%A6%E3%82%A3%E3%82%B8%E3%82%A7%E3%83%83%E3%83%88%E3%81%8B%E3%82%89%E5%A4%89%E6%9B%B4%E3%82%92%E4%BE%9D%E9%A0%BC 2%E2%80%93next-steps=%E6%89%8B%E9%A0%862--%E5%A4%89%E6%9B%B4%E5%BE%8C%E3%81%AE%E5%AF%BE%E5%BF%9C h_01HC72J0HAM13NY9EKNKG8R1CA=%E6%89%8B%E9%A0%862--%E5%A4%89%E6%9B%B4%E5%BE%8C%E3%81%AE%E5%AF%BE%E5%BF%9C troubleshooting-can%E2%80%99t-create-this-user=troubleshooting-can-t-create-this-user h_01HC72J0HAWRBVWGVT12W6M711=troubleshooting-can-t-create-this-user h_01HC72J0HANPD39FRCWSPMRY5D=resending-a-user-invitation h_01HC72J0HARYRSXHKX41A41MPG=resetting-twofactor-authentication-2fa" />
