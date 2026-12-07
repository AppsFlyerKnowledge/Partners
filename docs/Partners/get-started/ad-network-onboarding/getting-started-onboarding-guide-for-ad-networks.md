---
title: Getting started—onboarding guide for ad networks
metadata:
  keywords:
    - Ad Network
    - Advertisers
    - Ad Networks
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
    - Ad Networks
  created_at: '2019-03-28T08:41:59Z'
  edited_at: '2026-12-03T12:14:25Z'
  id: 360001300998
  locale: en-us
  section: Ad network onboarding
  section_id: 6551058566033
  url: >-
    https://support.appsflyer.com/hc/en-us/articles/360001300998-Getting-started-onboarding-guide-for-ad-networks
---
> **At a glance:** Complete integration with AppsFlyer by setting up and testing your attribution link and postback integrations. Understand the steps, timelines, and dependencies of the process.

<Image align="center" alt="AdNetworks_-_Onboarding__2_.png" src="https://files.readme.io/33217648d1f5c1ef327871b9b2ccfaadb6b9ae34fb2645ffcfbe187c378dd054-30603793569297.png" />

<div id="what-is-appsflyer" />

## What is AppsFlyer?

AppsFlyer, a leader in mobile attribution, welcomes you as our ad network integrated partner. This article is for ad networks that have completed AppsFlyer partner registration. If you want to register as a partner, you must ask an <Anchor target="_blank" href="/marketers/docs/set-up-an-integrated-partner#invite-new-partners-to-appsflyer">AppsFlyer customer (advertiser) to invite you to do so.</Anchor>

<div id="ad-network-onboarding" />

## Ad network onboarding

The steps required to integrate and the estimated time to complete them are listed in the **Onboarding steps** section of this article.

Integration means that:

* AppsFlyer records your engagements (clicks and impressions). The engagements are attributed according to the <Anchor target="_blank" href="/marketers/docs/appsflyer-attribution-model">AppsFlyer attribution model</Anchor>.
* Postbacks of the format required by you are sent to your endpoints.
* You can access AppsFlyer features like click signing, Protect360, Data Locker, and so on.

<div id="if-you-need-help" />

<Accordion title="If you need help">

* Look at the partner <Anchor target="_blank" href="/partners/docs/integrated-partners-faq">FAQ</Anchor>
* Consult the <Anchor target="_blank" href="/partners/docs/integration-requests-for-partners">Integration change requests</Anchor> article

</Accordion>

Consider:

* Time estimates in this article are based on our experience working with ad networks. Each integration is slightly different, so the actual times can vary.
* AppsFlyer supports many <Anchor target="_blank" href="/partners/docs/platforms-for-ad-networks">performance platforms</Anchor>. If you use one of the platforms on the list, you must review platform-specific instructions before integrating.

<div id="onboarding-steps" />

## Onboarding steps

**To integrate with AppsFlyer**:

1. [Complete part 1—integration and testing.](/docs/getting-started-onboarding-guide-for-ad-networks#part-1-integration-and-testing)
2. [Complete part 2—testing with advertiser apps.](/docs/getting-started-onboarding-guide-for-ad-networks#part-2-test-using-advertiser-apps)
3. [Complete part 3—use AppsFlyer dashboard and reporting tools.](/docs/getting-started-onboarding-guide-for-ad-networks#part-3-appsflyer-dashboard-and-reporting-options)

<div id="part-1-integration-and-testing" />

### Part 1: Integration and testing

<table><thead><tr><th>Action</th><th>Minutes required</th></tr></thead><tbody><tr><td>Wait for your registration approval email inviting you to complete the mandatory integration steps.</td><td>--</td></tr><tr><td colspan="2"><strong>Mandatory integration steps</strong> </td></tr><tr><td><a href="./self-serve-integration-management-for-ad-networks#attribution-link" target="_blank">Specify your attribution link</a>: Attribution links are URLs with macros. These macros are populated by you with actual values and sent to AppsFlyer each time a user clicks on a link. <br/>Note! If you use a performance network platform supported by AppsFlyer, you must consider the platform-specific instructions provided. See <a href="./platforms-for-ad-networks" target="_blank">Performance network guides.</a></td><td>60</td></tr><tr><td><a href="./self-serve-integration-management-for-ad-networks#default-postback" target="_blank">Specify postback macros</a>: Postbacks are URLs containing macros populated by AppsFlyer and sent to your servers in real-time after each conversion.</td><td>60</td></tr><tr><td>Log in to the <a href="https://hq1.appsflyer.com/auth/login" target="_blank">AppsFlyer dashboard</a> using the credentials provided. </td><td> </td></tr><tr><td><p>Upload your company logo as a PNG or JPEG image sized 2048 × 2048 px, up to 2 MB. </p><ol><li>In AppsFlyer, in the menu bar, select your email address &gt; <strong>Integration management</strong>. </li><li>On the <strong>Partner details</strong> tab, upload your company logo. </li><li>Click <strong>Save</strong>.</li></ol></td><td>5</td></tr><tr><td><p>Test the integration using AppsFlyer test apps:</p><ul><li><a href="./android-integration-testing-for-ad-networks" target="_blank">Android</a></li><li><a href="./ios-integration-testing-for-ad-networks" target="_blank">iOS</a></li></ul></td><td>10</td></tr><tr><td colspan="2"><strong>Optional integration steps</strong></td></tr><tr><td>[iOS] If your advertisers require AppsFlyer Aggregated Advanced Privacy, complete <a href="./self-serve-integration-management-for-ad-networks#advanced-privacy-and-skan-postbacks" target="_blank">Advanced Privacy</a> integration.</td><td>60</td></tr><tr><td>[iOS] If you run SKAdNetwork campaigns, complete <a href="./self-serve-integration-management-for-ad-networks#advanced-privacy-and-skan-postbacks" target="_blank">SKAdNetwork integration.</a></td><td>60</td></tr><tr><td><h4 id="authorized-agencies"><strong><span id="authorized-agencies"></span>Authorized agencies</strong></h4><p>Create and manage a list of agencies you approve to run campaigns through your network integration. This is done by entering their agency ID (af_prt) in the <a href="./set-up-your-list-of-authorized-agencies" target="_blank"><strong>Authorized agencies</strong></a> section of the Security center. To obtain the agency ID, the agency must contact you and provide it.</p></td><td>2</td></tr><tr><td colspan="2"><p><strong>Optional features and considerations</strong><br/> </p><p>Consider implementing integrations and options based on advertiser requirements.</p></td></tr><tr><td>To make sure that fraudulent clicks aren't sent using your partner identifier, implement <a href="./click-signing-for-ad-networks" target="_blank">click signing.</a></td><td>60+</td></tr><tr><td>For advertisers that implement Protect360 or validation rules, add <a href="./postback-macros-for-ad-networks#macrosinstalls-in-app-events-and-rejected-events" target="_blank">rejected attribution postbacks</a>.</td><td>15</td></tr><tr><td>Send cost to AppsFlyer by API. See <a href="./incost-api-for-ad-networks" target="_blank">InCost API</a>.</td><td>60+</td></tr><tr><td><a href="/marketers/docs/retargeting-attribution-guide" target="_blank">Retargeting integration</a>.</td><td>15</td></tr><tr><td><a href="/marketers/docs/measure-view-through-engagements" target="_blank">View-through attribution integration</a>.</td><td>15</td></tr></tbody></table>

<div id="part-2-test-using-advertiser-apps" />

### Part 2: Test using advertiser apps

In this part, you'll be testing your integration using an app that belongs to an advertiser. As such, you must contact the advertiser and ask them to complete some of the steps in this part. In this part, regard references to advertisers can also mean agencies if they are acting on behalf of an advertiser.

| Performed by | Action | Minutes required |
| --- | --- | --- |
| Advertiser | Turn on <Anchor target="_blank" href="/marketers/docs/set-up-an-integrated-partner#integration-tab">activate partner.</Anchor><br /><br />When on, AppsFlyer considers engagements brought by you as candidates for attribution. | 2 |
| Advertisers | Grant <Anchor target="_blank" href="/marketers/docs/set-up-an-integrated-partner#ad-network-permissions">ad network permissions*</Anchor> and add your team members.<br /><br />When on, app performance data is available in your AppsFlyer dashboard. Only listed team members can access the data. | 2 |
| Ad network | <Anchor target="_blank" href="/marketers/docs/user-management#creating-users">Add team members to your account</Anchor>. | 2 |
| Advertiser (admin) | <Anchor target="_blank" href="/marketers/docs/registering-test-devices">Register your test devices</Anchor>. Ask the advertiser to do this on your behalf. | 3 |
| Ad networks | <Anchor target="_blank" href="/partners/docs/test-marketer-campaign-integration-with-the-ad-network">Test the integration using advertiser apps.</Anchor> | 60 |

<div id="part-3-appsflyer-dashboard-and-reporting-options" />

### Part 3: AppsFlyer dashboard and reporting options

| Option |
| --- |
| <Anchor target="_blank" href="/partners/docs/integrated-partners-dashboard">Use the partner dashboard</Anchor>. |
| Get aggregated performance data via cloud storage with <Anchor target="_blank" href="/partners/docs/data-locker-for-partners">Data Locker</Anchor> for ad networks. |
| Get Protect360 <Anchor target="_blank" href="/marketers/docs/raw-data-export-page">raw data.</Anchor> |

<div id="integration-validation-period" />

## Integration validation period

To ensure the integrity of the AppsFlyer ecosystem and protect internal systems from invalid traffic, all new ad network integrations undergo a validation period. During this period, AppsFlyer thoroughly verifies the traffic and evaluates its quality before making the integration available to other advertisers in the <Anchor target="_blank" href="/marketers/docs/partner-integrations">Marketplace</Anchor>. Ad network integrations that don’t meet high-quality traffic criteria will face removal.

<div id="validation-periodfaq" />

### Validation period—FAQ

| **Question** | **Answer** |
| --- | --- |
| <span id="why-cant-advertisers-find-me-on-the-marketplace"></span>Why can’t advertisers find me in the Marketplace even though I've completed the integration? | During the validation period, your integration is visible only to the advertiser who referred you. After we've validated your traffic quality, you'll receive an email letting you know that your integration is available to all advertisers. |
| <span id="what-should-i-do-to-make-the-integration-available-for-all-advertiers"></span>What can I do to make sure my integration will be approved? | Deliver a significant volume of high-quality traffic for the advertiser who referred you. |
| <span id="when-should-i-expect-to-receive-the-validation-completion-email"></span>When should I expect to receive the validation completion email? | After we've been able to validate enough traffic, you'll receive an email notifying you that the validation period has ended. |
| <span id="can-i-know-the-current-status-of-the-validation-period"></span>Can I know the current status of my validation evaluation? | You'll know only when the validation period has ended, after receiving an email notification. |
| <span id="what-are-the-validation-criteria-based-on"></span>What are the validation criteria based on? | Validation criteria are based on <Anchor target="_blank" href="/marketers/docs/protect360-anti-fraud-guide">Protect360</Anchor> dynamic machine learning algorithms. Factors such as traffic quality, volume, and data validity overall are considered, combined with industry best practices. |
| <span id="another-adviertiser-wants-to-work-with-me"></span>What if another advertiser wants to start working with me during my validation period? | During the validation period, your integration is visible only to the referring advertiser. Other advertisers will be able to work with you after your validation period has ended successfully. |
| <span id="my-integration-fails"></span>What happens if my integration fails the validation? | The validation period may be extended to monitor for improvements in traffic quality, or your integration may be permanently removed from the AppsFlyer platform. You'll get notified in either case. |

<div data-zendesk-anchors="h_01J09255QNBFRV8DYZPGG990A0=what-is-appsflyer h_01J09255QN61VPW292PC2CH9KN=ad-network-onboarding h_01J09255QNGD66T140ERW4WP8Z=if-you-need-help h_01J09255QNZ9QXXFB54YRYCM8P=onboarding-steps h_01J09255QN35ZBKE2R2HDDZWSZ=part-1-integration-and-testing h_01J0JS136CTYEF6F29H8R1NV29=authorized-agencies h_01J09255QP11XJD3C83VZZXXQZ=part-2-test-using-advertiser-apps h_01J09255QPSSD8CF0HR059RWXZ=part-3-appsflyer-dashboard-and-reporting-options h_01J09255QP82ZYZDJMA74SRYGZ=integration-validation-period validation-period%E2%80%94faq=validation-periodfaq h_01J09255QP77BME57P9B7S222V=validation-periodfaq" />
