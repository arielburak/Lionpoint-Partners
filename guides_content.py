# -*- coding: utf-8 -*-
"""Guide page content for lionpointpartners.com /guides/.

Each guide: slug, title (<=60 chars, brand suffix appended by generator),
meta (<=155 chars), h1, lead (HTML), sections [{h2, html}], faqs [{q, a}],
related [paths], updated.
"""

UPDATED = "2026-10-20"

DISCLAIMER = (
    "<p>This guide is general information, not legal advice. Ethics rules, "
    "partnership agreements and state law vary, so talk with your own counsel "
    "about your situation.</p>"
)


def _sources(items):
    lis = "".join('<li><a href="%s">%s</a></li>' % (u, t) for t, u in items)
    return DISCLAIMER + "<ul>" + lis + "</ul>"


# Source URLs (each opened and read while writing these guides)
NALSC_CODE = ("NALSC Code of Ethics", "https://nalsc.org/code-of-ethics/")
NALSC_ULPQ_INFO = ("NALSC, U-LPQ information page", "https://nalsc.org/u-lpq-information/")
NALSC_ULPQ_FAQ = ("NALSC, U-LPQ frequently asked questions", "https://nalsc.org/u-lpq-faq/")
NALSC_ULPQ_FORM = ("NALSC Universal Lateral Partner Questionnaire, Part 1 (form)",
                   "https://nalsc.org/wp-content/uploads/2024/03/NALSC-U-LPQ-Form_4-1-24.docx")
NALSC_ULPQ_CONF = ("NALSC U-LPQ, Part 2 conflicts and portable clients addendum",
                   "https://nalsc.org/wp-content/uploads/2024/03/U-LPQ-ADDENDUM-Conflicts_4_1_24.xlsx")
NALSC_FEE = ("NALSC, Legal Recruiter Fee Agreement Checklist",
             "https://nalsc.org/wp-content/uploads/2020/06/Legal-Recruiter-Fee-Agreement-Checklist.pdf")
BLOOMBERG_2024 = ("Bloomberg Law, Lateral Partner Recruiting Must Focus on Honesty and Clear Data (May 2024)",
                  "https://news.bloomberglaw.com/us-law-week/lateral-partner-recruiting-must-focus-on-honesty-and-clear-data")
ATL_ANATOMY = ("Above the Law, Partners in Practice: Anatomy of a Lateral Move, Part II (2012)",
               "https://abovethelaw.com/2012/11/partners-in-practice-anatomy-of-a-lateral-move-part-ii/")
ABA_R16 = ("ABA Model Rule 1.6, Confidentiality of Information",
           "https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_6_confidentiality_of_information/")
ABA_R110 = ("ABA Model Rule 1.10, Imputation of Conflicts of Interest",
            "https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_1_10_imputation_of_conflicts_of_interest_general_rule/")
ABA_R56 = ("ABA Model Rule 5.6, Restrictions on Rights to Practice",
           "https://www.americanbar.org/groups/professional_responsibility/publications/model_rules_of_professional_conduct/rule_5_6_restrictions_on_rights_to_practice/")
ABA_R56_HIST = ("ABA Ethics 2000 Commission, Rule 5.6 and comments",
                "https://www.americanbar.org/groups/professional_responsibility/policy/ethics_2000_commission/e2k_56_202/")
OP489 = ("Summary of ABA Formal Opinion 489 (Dec. 4, 2019)",
         "https://ezel.ai/ethics-opinions/aba/489-notice-when-lawyers-change-firms")
OP489_LERCH = ("Law firm commentary on ABA Formal Opinion 489: The Client Comes First",
               "https://www.lerchearly.com/news/the-client-comes-first-the-client-is-not-chattel-its-the-clients-choice-lessons-from-aba-commn-on-ethics-profl-responsibility-formal-op-489-2019/")
OP489_PULL = ("Law firm commentary, When Lawyers Depart: Ethical Obligations",
              "https://pullcom.com/newsroom-publications-When-Lawyers-Depart-Ethical-Obligations")
OP99 = ("Summary of ABA Formal Opinion 99-414 (Sept. 8, 1999)",
        "https://ezel.ai/ethics-opinions/aba/99-414-ethical-obligations-when-changing-firms")
LMICK = ("Kentucky Bench & Bar, Movin' On Redux (discussion of Opinion 99-414)",
         "https://lmick.com/resources/subject-index/item/movin-on-redux")
NYLE = ("New York Legal Ethics Reporter, Avoiding Accessorial Liability in Lateral Partner Recruiting",
        "https://www.newyorklegalethics.com/?p=880")
GIBBS = ("Case brief of the 2000 New York Appellate Division decision on departing partners",
         "https://www.casebriefs.com/blog/law/corporations/corporations-keyed-to-hamilton/the-partnership/gibbs-v-breed-abbot-morgan/")
ABAJ_2008 = ("ABA Journal, on recruiter fee levels (Jan. 2008)",
             "https://www.abajournal.com/news/article/seeking_to_shore_up_its_ranks_akerman_pays_top_dollar_to_recruiters")
ABAJ_2011 = ("ABA Journal, arbitrator orders placement fee paid after a firm combination (May 2011)",
             "https://abajournal.com/news/article/bingham_must_pay_recruiter_for_mckee_acquisition_arbitrator_orders")
NYLJ_2018 = ("New York Law Journal, In Law Firm Battles Over Placement Fees, 2 Courts Side With Recruiters (Oct. 2018)",
             "https://www.gerardfoxlaw.com/sites/default/files/2020-07/in-law-firm-battles-over-placement-fees-2-courts-side-with-recruiters-_-new-york-law-journal.pdf")
ABAJ_2023 = ("ABA Journal, firm suit seeks recruiter refund for a lateral partner who soon left (Oct. 2023)",
             "https://abajournal.com/news/article/biglaw-firms-suit-seeks-a-recruiter-refund-for-lateral-partner-who-soon-left")
AMNY_2026 = ("amNewYork, Op-ed: Regulation in the legal recruiting industry (Oct. 2026)",
             "https://www.amny.com/law/op-ed-regulation-legal-recruiting/")
TX_SERIES = ("Texas Bar Practice, Partner Compensation Structure Series (directory)",
             "http://www.texasbarpractice.com/law-practice-management/article/compensation-structures-series/")
TX_MOD = ("Texas Bar Practice, Part 5: Modified Lockstep",
          "https://www.texasbarpractice.com/law-practice-management/part-5-modified-lockstep/")
TX_EWYK = ("Texas Bar Practice, Part 6: Eat What You Kill",
           "https://www.texasbarpractice.com/law-practice-management/maintaining/part-6-eat-what-you-kill/")
ATL_BLACKBOX = ("Above the Law, Inside Straight: Analyzing Black Box Compensation (2012)",
                "https://abovethelaw.com/2012/08/inside-straight-analyzing-black-box-compensation")
ABAJ_CLOSED = ("ABA Journal, Partner Pay Secret at Some Firms (Aug. 2007)",
               "https://www.abajournal.com/news/article/partner_pay_secret_at_some_firms")
ABAJ_LOCKSTEP = ("ABA Journal, on a firm moving from strict to modified lockstep (Dec. 2021)",
                 "https://www.abajournal.com/news/article/cravath-abandons-strict-lockstep-compensation-for-partners")
ABAJ_CAPITAL = ("ABA Journal, Firms Raise Partners' Contributions, Delay Payback (May 2014)",
                "https://www.abajournal.com/magazine/article/firms_raise_partners_contributions_delay_payback")
ABAJ_CLAWBACK = ("ABA Journal, firms discourage lateral departures with bonus clawbacks and other financial terms (June 2016)",
                 "https://abajournal.com/news/article/law_firms_discourage_lateral_departures_with_bonus_clawbacks_and_other_fina")
HLS_SALARIED = ("Harvard Law School Center on the Legal Profession, The Salaried Partner Dilemma: Part I (2025)",
                "https://clp.law.harvard.edu/knowledge-hub/insights/the-salaried-partner-dilemma-part-i/")
WIKI_PARTNER = ("Wikipedia, Partner (business rank)", "https://en.wikipedia.org/wiki/Partner_(business_rank)")


GUIDES = [
    # ------------------------------------------------------------------ 1
    {
        "slug": "lateral-partner-questionnaire",
        "title": "Lateral Partner Questionnaire (LPQ): How to Complete It",
        "meta": "What a lateral partner questionnaire asks, how firms use and check it, and how to complete each section accurately without exposing client confidences.",
        "h1": "The Lateral Partner Questionnaire: What It Asks and How to Complete It",
        "lead": "<p>A lateral partner questionnaire (LPQ) is the disclosure form a law firm asks a partner candidate to complete before it makes an offer. It covers your background, your financial history, your clients and adverse parties for conflicts, and any claims or disciplinary history, and the firm relies on your answers when it decides whether to admit you.</p>",
        "sections": [
            {
                "h2": "What the LPQ is and when you will see it",
                "html": (
                    "<p>Most firms ask for an LPQ once meetings have gone well and both sides are serious, often near the end of the process. It is the firm's main written diligence tool on a lateral partner and the starting point for its conflicts check.</p>"
                    "<p>Every firm has its own form, and many run 10 to 15 pages. To cut down on repeat work, the National Association of Legal Search Consultants (NALSC) published a Universal Lateral Partner Questionnaire, the U-LPQ. NALSC says it covers about 80 percent of what most firms ask, and it expects firms that accept it to add their own supplement for the rest.</p>"
                    "<p>Whatever form you get, treat it as a signed statement. The U-LPQ, like most firm versions, ends with a certification that the information is accurate and complete.</p>"
                ),
            },
            {
                "h2": "The sections firms typically ask about",
                "html": (
                    "<p>Using the NALSC form as a guide, expect questions in these areas:</p>"
                    "<ul>"
                    "<li><strong>Biography and practice.</strong> Contact details, practice area, a short summary of your practice, the office you want, education, clerkships, bar admissions and whether you are in good standing everywhere you are admitted.</li>"
                    "<li><strong>Employment history.</strong> Every legal job since law school, your title at each, whether you were equity or non-equity and for what dates, why you left, and whether each departure was entirely voluntary.</li>"
                    "<li><strong>Rates and hours.</strong> Your standard and effective billing rates for the current year and the two prior years, alternative fee arrangements, your billable and non-billable hours, and your realization rate.</li>"
                    "<li><strong>Book of business and collections.</strong> Collections from work you originated, including work done by others on those clients, plus how your current firm defines origination credit and whether it lets more than one partner claim full credit for the same work.</li>"
                    "<li><strong>Business projections.</strong> A minimum, realistic and optimistic estimate of what you expect to generate at the new firm for the rest of this year and the next two years.</li>"
                    "<li><strong>Team and support.</strong> The associates, counsel and staff you need, their levels and rates, your marketing budget, and any special resources your practice depends on.</li>"
                    "<li><strong>Conflicts.</strong> A list of clients and matters for the past three years, with adverse and related parties, and any affiliates that client guidelines require the firm to search.</li>"
                    "<li><strong>Non-client conflicts.</strong> Board and fiduciary roles, investment authority, business dealings with or ownership in clients, and family ties to clients, judges or court staff.</li>"
                    "<li><strong>Claims and discipline.</strong> Malpractice claims, bar complaints or discipline, court sanctions, government investigations, significant fee disputes, tax filing status and bankruptcy.</li>"
                    "<li><strong>Restrictions.</strong> Whether your current firm has a notice period, non-solicitation or similar provision that applies to you.</li>"
                    "</ul>"
                    "<p>Compensation history is a special case. Some jurisdictions limit what employers may ask about pay history, and NALSC left those questions out of its form for that reason. Many forms still ask whether you are paid on a W-2 or a K-1. If a firm's form asks for pay history, ask us or the firm what applies where you are.</p>"
                ),
            },
            {
                "h2": "Protecting client confidences",
                "html": (
                    "<p>The conflicts section is where partners worry most about confidentiality, and for good reason. ABA Model Rule 1.6(b)(7) allows a lawyer to reveal information to detect and resolve conflicts arising from a change of employment, but only if the disclosure would not compromise the attorney-client privilege or otherwise prejudice the client. Your state's version of the rule controls, so check it.</p>"
                    "<p>In practice that means:</p>"
                    "<ul>"
                    "<li>Give enough detail for a conflicts search: client names, parties and a short matter description. Leave out strategy and privileged facts.</li>"
                    "<li>Use a generic description where a matter is not public or the client would object to disclosure.</li>"
                    "<li>Check your clients' outside counsel guidelines. Some state that the guidelines themselves are confidential.</li>"
                    "<li>Do not attach reports, ledgers or schedules pulled from your firm's accounting system. The NALSC form says this directly. Use your own figures and explain them.</li>"
                    "</ul>"
                ),
            },
            {
                "h2": "Accuracy and how firms check your answers",
                "html": (
                    "<p>An LPQ is not a pitch. Firms compare it against what they learn in meetings, and a figure that looks inflated can end a process faster than a modest one. Diligence practitioners writing in Bloomberg Law in 2024 described the LPQ as only one diligence tool and stressed follow-up questions and checking to separate business likely to follow a partner from broader future potential.</p>"
                    "<p>Expect firms to:</p>"
                    "<ul>"
                    "<li>Ask how your firm defines origination and realization, and how it splits credit.</li>"
                    "<li>Match your rates, hours and collections against each other to see if the numbers hang together.</li>"
                    "<li>Ask for references from top clients and from your current and prior firms, usually late in the process.</li>"
                    "<li>Run their own background and conflicts checks.</li>"
                    "</ul>"
                    "<p>Once you join, your actual collections become the real check on the projections you gave. That alone is a good reason to be conservative.</p>"
                ),
            },
            {
                "h2": "Common mistakes",
                "html": (
                    "<ul>"
                    "<li><strong>Optimistic projections presented as realistic.</strong> Use all three tiers honestly and explain what each depends on, such as conflicts clearing or a specific capability at the new firm.</li>"
                    "<li><strong>Undefined terms.</strong> Your firm's origination credit may not mean what the new firm assumes. Say how it works.</li>"
                    "<li><strong>Mixing standard and effective rates.</strong> Label which is which.</li>"
                    "<li><strong>Thin conflicts lists.</strong> A missed adverse party found late can delay or end an offer.</li>"
                    "<li><strong>Skipping the catch-all questions.</strong> Most forms ask whether anything else could affect the partnership's view of you. If there is something, disclose it or ask to discuss it in person.</li>"
                    "<li><strong>Slow turnaround.</strong> A delayed LPQ is a common reason a process stalls.</li>"
                    "<li><strong>Inconsistent versions.</strong> If you are talking to more than one firm, keep one master set of figures so your answers match.</li>"
                    "</ul>"
                ),
            },
            {
                "h2": "How we help",
                "html": (
                    "<p>We walk partners through each section, keep a master version of the figures, and flag answers that need context before a firm sees them. You sign the form and the numbers are yours. As a NALSC member we follow its Code of Ethics, which requires us to give firms the most accurate information we know and to submit you only with your express prior consent.</p>"
                ),
            },
            {
                "h2": "Sources",
                "html": _sources([NALSC_ULPQ_INFO, NALSC_ULPQ_FAQ, NALSC_ULPQ_FORM, NALSC_ULPQ_CONF,
                                  ABA_R16, BLOOMBERG_2024, ATL_ANATOMY, NALSC_FEE, NALSC_CODE]),
            },
        ],
        "faqs": [
            {"q": "When do firms ask for the LPQ?",
             "a": "Usually after initial meetings go well and before an offer. It often arrives near the end of the process, alongside the conflicts check."},
            {"q": "Can I use the same LPQ for several firms?",
             "a": "Some firms accept the NALSC U-LPQ, often with their own supplement. Even when a firm requires its own form, keeping one master set of figures saves time and keeps your answers consistent."},
            {"q": "Do I have to name every client?",
             "a": "Firms need enough information to run conflicts, usually clients, parties and a short matter description for a set period. You may describe sensitive matters generically and should not disclose privileged details."},
            {"q": "What if my projections depend on things outside my control?",
             "a": "Say so. The NALSC form invites you to explain what your estimates depend on, such as conflicts clearing or specific resources at the new firm."},
            {"q": "Is the LPQ confidential?",
             "a": "Firms generally limit who sees it, but you should still disclose only what conflicts and diligence require. Ask the firm who will see it if that matters to you."},
        ],
        "related": ["/practices/", "/markets/", "/market-pulse/", "/about/", "/contact/"],
        "updated": UPDATED,
    },
    # ------------------------------------------------------------------ 2
    {
        "slug": "legal-recruiter-fees",
        "title": "How Legal Recruiter Fees Work",
        "meta": "Who pays a legal recruiter, contingency vs retained searches, how fees and guarantees are set in public reporting, and why attorneys pay nothing.",
        "h1": "How Legal Recruiter Fees Work",
        "lead": "<p>In lateral attorney hiring, the law firm that hires you pays the recruiter's fee under its own agreement with the search firm, so the attorney pays nothing. Most of these agreements are contingency arrangements, meaning the firm owes a fee only if it hires someone the recruiter introduced.</p>",
        "sections": [
            {
                "h2": "Who pays, and why you pay nothing",
                "html": (
                    "<p>Search firms sign fee agreements with law firms, not with candidates. If a firm hires a lawyer the recruiter introduced, the firm pays the fee. You never receive a bill from us, and you do not sign a fee agreement with us.</p>"
                    "<p>That model is also why a reputable recruiter needs your permission before sending your name anywhere. The NALSC Code of Ethics requires that candidates be submitted only with their express prior consent.</p>"
                ),
            },
            {
                "h2": "Contingency, retained and hybrid searches",
                "html": (
                    "<p>NALSC's fee agreement checklist describes three types of agreement:</p>"
                    "<ul>"
                    "<li><strong>Contingency.</strong> The most common. The firm pays only when a placement is completed. These agreements are usually not exclusive, so several recruiters can hold one with the same firm.</li>"
                    "<li><strong>Retained.</strong> Usually exclusive. The firm commits to pay, upfront or in installments, to secure one recruiter's focus on a search.</li>"
                    "<li><strong>Hybrid, sometimes called container.</strong> Part retainer, part contingency. NALSC notes that many arrangements called retainers today are really hybrids, because the final payment is tied to filling the role.</li>"
                    "</ul>"
                ),
            },
            {
                "h2": "How the fee is calculated",
                "html": (
                    "<p>Fees are usually set as a percentage of the hired lawyer's first-year compensation. Exact terms vary by firm and are rarely published, but reported cases and press coverage give a sense of the range:</p>"
                    "<ul>"
                    "<li>A 2008 ABA Journal report said fees are typically no more than 25 percent of a lawyer's starting salary.</li>"
                    "<li>A 2011 arbitration covered by the ABA Journal involved an agreement for 30 percent of projected annualized base compensation, capped at $1.5 million.</li>"
                    "<li>A 2018 New York Law Journal article described an agreement for 25 percent of first-year base compensation, with a separate fee schedule for groups of two or more attorneys from the same firm.</li>"
                    "<li>A 2026 op-ed in amNewYork described the customary fee as 25 to 30 percent of compensation.</li>"
                    "</ul>"
                    "<p>NALSC notes that percentages can vary with the type of role, the urgency of the need, sliding scales for multiple hires and the economy, and that some agreements cap the fee on larger hires.</p>"
                ),
            },
            {
                "h2": "Guarantees and refunds",
                "html": (
                    "<p>Most agreements include a guarantee. If the lawyer leaves within a set period, the recruiter refunds part or all of the fee. NALSC says guarantee clauses usually cover three things: how long the guarantee lasts, how the refund is calculated, and how long the recruiter has to pay it.</p>"
                    "<p>One agreement described in a 2023 lawsuit reported by the ABA Journal used a sliding-scale refund, with the full fee refundable if the partner left within three months. Terms like these give firms a reason to trust a recruiter's judgment about fit, and give recruiters a reason to care about fit, not just a signed offer.</p>"
                ),
            },
            {
                "h2": "Candidate ownership and duplicate submissions",
                "html": (
                    "<p>Fee agreements usually set out how a firm credits a submission and how long that credit lasts. NALSC calls this the length of candidate ownership. Many large firms now require submissions through an online portal, and NALSC notes that using the portal has become a firm rule for getting submission credit at most firms that have one.</p>"
                    "<p>For you, the practical rule is simple. Do not let two recruiters send your name to the same firm. A duplicate submission can create a fee dispute between the recruiters and the firm, and that can complicate your candidacy there. Agree up front which recruiter is presenting you to which firms, and keep a list.</p>"
                ),
            },
            {
                "h2": "What the NALSC Code of Ethics requires",
                "html": (
                    "<p>NALSC is the national association of legal search firms. Its members agree to a Code of Ethics as a condition of membership. Among other things, members must:</p>"
                    "<ul>"
                    "<li>Give employers and candidates the most accurate information known to them, and not withhold information either side would reasonably consider essential.</li>"
                    "<li>Submit candidates only with the candidate's express prior consent.</li>"
                    "<li>Keep information a candidate shares in confidence confidential, subject to duties to the employer.</li>"
                    "<li>Make every submission the candidate authorizes and report back on the results in a timely way.</li>"
                    "<li>Not exert undue influence on a candidate.</li>"
                    "<li>Not solicit a lawyer they placed while that lawyer remains at the firm that paid the fee.</li>"
                    "</ul>"
                    "<p>Violations can lead to censure, suspension or expulsion from the association. NALSC is a professional association, not a regulator, so its authority reaches only its members.</p>"
                ),
            },
            {
                "h2": "Questions to ask any recruiter",
                "html": (
                    "<ul>"
                    "<li>Do you have a fee agreement with this firm, and are you authorized to present me there?</li>"
                    "<li>Will you send my name anywhere without asking me first?</li>"
                    "<li>Are you a NALSC member and bound by its Code of Ethics?</li>"
                    "<li>Who at the firm will see my information?</li>"
                    "</ul>"
                ),
            },
            {
                "h2": "Sources",
                "html": _sources([NALSC_FEE, NALSC_CODE, ABAJ_2008, ABAJ_2011, NYLJ_2018, ABAJ_2023, AMNY_2026]),
            },
        ],
        "faqs": [
            {"q": "Do I pay anything to work with a legal recruiter?",
             "a": "No. The hiring firm pays the fee under its agreement with the search firm. You do not sign a fee agreement or receive a bill."},
            {"q": "How much do law firms pay recruiters?",
             "a": "Terms vary and are rarely published. Press and case reports have described fees of about 25 to 30 percent of first-year compensation, sometimes with caps and sliding scales."},
            {"q": "What is the difference between contingency and retained search?",
             "a": "In a contingency search the firm pays only if it hires a candidate the recruiter introduced. In a retained search the firm commits to pay for one recruiter's dedicated effort, usually on an exclusive basis."},
            {"q": "What happens if two recruiters submit me to the same firm?",
             "a": "It can create a dispute over who earned the fee, and the firm may hold your candidacy until it is resolved. Agree with each recruiter in advance which firms they will present you to."},
            {"q": "Can a recruiter send my resume without my permission?",
             "a": "A NALSC member may not. Its Code of Ethics requires the candidate's express prior consent before any submission."},
        ],
        "related": ["/about/", "/contact/", "/associates/", "/practices/", "/markets/"],
        "updated": UPDATED,
    },
    # ------------------------------------------------------------------ 3
    {
        "slug": "partner-lateral-move-timeline",
        "title": "How Long a Partner Lateral Move Takes, Stage by Stage",
        "meta": "The stages of a partner lateral move, from first conversation and firm meetings to the LPQ, conflicts, offer, vote, notice and client transition.",
        "h1": "How Long a Partner Lateral Move Takes",
        "lead": "<p>A partner lateral move usually takes a few months from the first serious conversation to the first day at the new firm, though some close in weeks and others take much longer. Timing depends most on how fast meetings get scheduled, how quickly the questionnaire and conflicts check are done, and how the departure is handled.</p>",
        "sections": [
            {
                "h2": "What published sources say about timing",
                "html": (
                    "<p>There is no standard clock. A 2012 Above the Law article by a partner recruiter described about two months as fast, three to four months as average, and some searches running about twice that. Diligence practitioners writing in Bloomberg Law in 2024 said processes that took four to six months before the pandemic now often run four to six weeks at firms that have streamlined.</p>"
                    "<p>Both can be true. The stages below are the same either way. What changes is how long each one waits.</p><p>Keep in mind that the clock does not stop at the offer. Notice, client transition and setting up your practice at the new firm add their own time, and they are the part of the process where care matters most.</p>"
                ),
            },
            {
                "h2": "Stage 1: First conversation",
                "html": (
                    "<p>The first call is about you, not a firm. What is working at your current firm, what is not, what clients need that you cannot deliver now, and what a better platform would look like. Nothing goes to a firm at this stage. A NALSC member recruiter may submit you only with your express prior consent.</p>"
                ),
            },
            {
                "h2": "Stage 2: Targeting",
                "html": (
                    "<p>Together we build a short list of firms where your practice and clients make sense, and where conflicts are unlikely to block your key relationships. Some firms are approached on a no-names basis first, with a short practice description, to test interest before your name is shared.</p>"
                ),
            },
            {
                "h2": "Stage 3: Firm meetings",
                "html": (
                    "<p>If a firm is interested, it sets an initial meeting with the hiring partner or practice leaders. Strong candidates then usually go through two or more further rounds, and a visit to the firm's home office is common. Scheduling is often the slowest part, especially in summer and at year end.</p>"
                ),
            },
            {
                "h2": "Stage 4: Business plan and LPQ",
                "html": (
                    "<p>Once interest is real, the firm asks for billing and client information, often in a business plan, and then a lateral partner questionnaire covering your history, finances, clients and any claims. Delay here is a common reason a process stalls. See our guide to the LPQ for what it asks.</p>"
                ),
            },
            {
                "h2": "Stage 5: Conflicts check",
                "html": (
                    "<p>The firm runs your client and adverse party list through its conflicts system. Under ABA Model Rule 1.10, a conflict of one lawyer at a firm is generally imputed to the others, so a single matter can matter a lot. The Model Rule allows screening of a lateral in some situations involving former clients, but state rules differ. Some conflicts can be cleared with client consent; others mean a client cannot come, or a firm is not the right fit. Business conflicts with a firm's major clients can matter as much as legal ones.</p>"
                ),
            },
            {
                "h2": "Stage 6: Offer and partnership vote",
                "html": (
                    "<p>The firm's executive or management committee decides whether to make an offer and on what terms, including compensation, title and any guarantee. At many firms the offer is contingent on a partnership vote, which is usually routine once the committee has approved. Offers are also often contingent on references, which firms tend to request after you accept.</p>"
                ),
            },
            {
                "h2": "Stage 7: Notice and departure",
                "html": (
                    "<p>Read your partnership agreement before you give notice. Many include notice periods and other departure terms. ABA Formal Opinion 489 (2019) says a firm may ask for a short notice period to allow an orderly transition, but cannot apply it so rigidly that it limits a client's choice of counsel. Once the firm knows you are leaving, it may not restrict your prompt notice to clients you serve.</p>"
                    "<p>Depending on how the departure goes, this stage can take days or weeks.</p>"
                ),
            },
            {
                "h2": "Stage 8: Client transition",
                "html": (
                    "<p>Clients decide who represents them. Opinion 489 recommends a joint notice from you and the firm that gives clients the choice to stay, move with you, or pick someone else. Files move where the client directs, and firms and departing lawyers are expected to cooperate so files are current. Plan for written client direction on file transfers and for engagement letters at the new firm. Integration continues well after day one.</p>"
                ),
            },
            {
                "h2": "What speeds a move up or slows it down",
                "html": (
                    "<ul>"
                    "<li><strong>Faster:</strong> clear goals, a short target list, quick turnaround on the LPQ, and a clean conflicts list.</li>"
                    "<li><strong>Slower:</strong> holiday and summer calendars, multi-office interview rounds, unresolved conflicts, and a partnership agreement with long notice terms.</li><li><strong>Either way:</strong> moving with a team adds steps, because each lawyer needs an offer and conflicts must clear for every client expected to move.</li>"
                    "</ul>"
                ),
            },
            {
                "h2": "Sources",
                "html": _sources([ATL_ANATOMY, BLOOMBERG_2024, NALSC_CODE, ABA_R110, OP489, OP489_LERCH, OP489_PULL, NALSC_ULPQ_FORM]),
            },
        ],
        "faqs": [
            {"q": "How long does a partner lateral move take?",
             "a": "Published estimates range from a few weeks at streamlined firms to several months, with three to four months a commonly cited average. Each stage can add time."},
            {"q": "What usually causes delays?",
             "a": "Scheduling interviews, slow completion of the lateral partner questionnaire, and conflicts that need client consent or further analysis."},
            {"q": "Is the partnership vote a real risk?",
             "a": "At most firms it follows committee approval and is usually routine, but offers are often made contingent on it, so treat it as a formal step."},
            {"q": "Should I tell clients before I give notice?",
             "a": "Rules differ by state and by your partnership agreement. Opinion 489 and state case law favor telling the firm at the same time or first, so get advice before contacting any client."},
            {"q": "When do references happen?",
             "a": "Firms often request client and firm references late, sometimes after you accept the offer, and make the offer contingent on them."},
        ],
        "related": ["/practices/", "/markets/", "/market-pulse/", "/about/", "/contact/"],
        "updated": UPDATED,
    },
    # ------------------------------------------------------------------ 4
    {
        "slug": "portable-book-of-business",
        "title": "What Counts as a Portable Book of Business",
        "meta": "What makes a book of business portable: relationship vs institutional clients, origination vs working credit, conflicts, client choice and Rule 5.6.",
        "h1": "What Counts as a Portable Book of Business",
        "lead": "<p>A portable book of business is the work your clients are likely to send you at a new firm because they choose you, not your current firm. Firms judge it by client, looking at your relationship, your collections history, and whether conflicts at the new firm would let the work come.</p>",
        "sections": [
            {
                "h2": "Clients are not property",
                "html": (
                    "<p>Start with the rule that matters most. ABA Formal Opinion 489 (2019) says plainly that clients are not property. The client decides who represents it going forward, subject to conflicts. ABA Formal Opinion 99-414 (1999) said the same thing earlier: notice to clients must make clear that the client has the ultimate right to decide who continues the work.</p>"
                    "<p>So no book is portable in a legal sense. What firms really ask is how likely each client is to choose to follow you.</p>"
                ),
            },
            {
                "h2": "Rule 5.6 and restrictions on leaving",
                "html": (
                    "<p>ABA Model Rule 5.6(a) bars lawyers from making a partnership, employment or similar agreement that restricts a lawyer's right to practice after leaving, except for an agreement about retirement benefits. The comment explains that these limits hurt both lawyers' autonomy and clients' freedom to choose counsel.</p>"
                    "<p>Opinion 489 adds that a firm's notice period cannot be applied so rigidly that it interferes with client choice, and that financial penalties that work as restrictions on practice are improper. Commentators note that courts have often struck down financial disincentives to competitive departures. State versions of the rule and state case law vary, so check yours.</p>"
                ),
            },
            {
                "h2": "Relationship clients and institutional clients",
                "html": (
                    "<p>The most useful distinction is between clients who hired you and clients who hired the firm.</p>"
                    "<ul>"
                    "<li><strong>Relationship clients</strong> came to you directly or followed you before. You are their main contact, they call you first, and other partners at your firm work for them through you.</li>"
                    "<li><strong>Institutional clients</strong> have ties across many partners and practices, may work with your firm under a panel or firm-wide arrangement, and value the platform as much as any one lawyer.</li>"
                    "</ul>"
                    "<p>Plenty of partners do excellent work for institutional clients and bring little of it with them. The NALSC questionnaire asks candidates to explain, client by client, anything that could cause a client to stay, such as deep relationships with other key partners. Answer that honestly.</p>"
                ),
            },
            {
                "h2": "Originations, working credit and collections",
                "html": (
                    "<p>Firms count credit in different ways, which is why LPQs ask you to explain your firm's definitions.</p>"
                    "<ul>"
                    "<li><strong>Origination credit</strong> goes to the partner who brought in the client or matter, even if others do most of the work.</li>"
                    "<li><strong>Working credit</strong> follows the hours you personally bill, whoever originated the matter.</li>"
                    "<li><strong>Collections</strong> are what clients actually paid, after discounts and write-offs. LPQs ask for collections, not just billings.</li>"
                    "</ul>"
                    "<p>Some firms let more than one partner claim full credit for the same work, and the NALSC form asks about this directly. If your origination numbers are shared, say how.</p>"
                ),
            },
            {
                "h2": "Conflicts can decide portability",
                "html": (
                    "<p>A client who wants to follow you is only portable if the new firm can take the work. Under ABA Model Rule 1.10, a conflict for one lawyer is generally imputed to the whole firm. A new firm that represents a client's adversary may be unable to take the matter, and a firm whose major client competes with yours may decline for business reasons even without a legal conflict.</p>"
                    "<p>That is why the NALSC conflicts addendum asks, for each client, about adverse parties, related parties, and key competitors that would present a legal or business conflict. A large book that cannot clear conflicts at a given firm is not portable there.</p>"
                ),
            },
            {
                "h2": "How firms assess a book",
                "html": (
                    "<p>The NALSC portable clients worksheet shows the questions firms ask, client by client:</p>"
                    "<ul>"
                    "<li>Is the client portable, and is each matter portable?</li>"
                    "<li>How likely is the client to move, on a scale you set out?</li>"
                    "<li>What did the client pay over the current year and the past two years?</li>"
                    "<li>What do you project for the first and second years, at low, medium and high?</li>"
                    "</ul>"
                    "<p>Writing in Bloomberg Law in 2024, diligence practitioners said firms should use follow-up questions and checking to separate projected portable business from a partner's broader future potential. Client references, usually late in the process, are part of that.</p>"
                ),
            },
            {
                "h2": "Being honest about your book",
                "html": (
                    "<p>The partners who move well are the ones whose projections hold up. Sort your clients into those very likely to move, those that might, and those that will stay, and explain the reasons. A modest, credible book is easier to place than a large one that a firm doubts.</p>"
                    "<p>Do not solicit clients before you have told your firm you are leaving. Courts in some states, including New York's highest court, have treated secret pre-departure solicitation as a breach of a partner's duties. See our guide to group moves for the sequence.</p>"
                ),
            },
            {
                "h2": "Sources",
                "html": _sources([OP489, OP489_LERCH, OP99, ABA_R56, ABA_R56_HIST, ABA_R110,
                                  NALSC_ULPQ_FORM, NALSC_ULPQ_CONF, BLOOMBERG_2024, NYLE]),
            },
        ],
        "faqs": [
            {"q": "Can my firm stop my clients from following me?",
             "a": "Under the ABA approach, no. Clients choose their lawyers, and Model Rule 5.6 bars agreements that restrict a lawyer's right to practice after leaving, other than for retirement benefits. State rules vary."},
            {"q": "Do firms care about originations or collections?",
             "a": "Both, but collections matter most because they show what clients actually paid. Explain how your firm defines and splits origination credit."},
            {"q": "Is institutional client work portable?",
             "a": "Sometimes, but less often. Clients with ties to many partners at your firm or firm-wide arrangements are less likely to move with one lawyer."},
            {"q": "How do conflicts affect my book?",
             "a": "A client can only come if the new firm can take the work. Legal conflicts and business conflicts with the firm's existing clients can both block a move."},
            {"q": "Should I contact clients before I resign?",
             "a": "Get advice first. Courts in some states treat secret pre-departure solicitation of firm clients as a breach of a partner's duties."},
        ],
        "related": ["/practices/", "/practices/mergers-acquisitions/", "/markets/", "/about/", "/contact/"],
        "updated": UPDATED,
    },
    # ------------------------------------------------------------------ 5
    {
        "slug": "law-firm-partner-compensation-models",
        "title": "Law Firm Partner Compensation Models Explained",
        "meta": "Lockstep, modified lockstep, black box and eat what you kill pay, equity vs non-equity partners, capital contributions, and how each model affects a move.",
        "h1": "Law Firm Partner Compensation Models Explained",
        "lead": "<p>Law firms pay partners under a few basic models: lockstep (pay by seniority), modified lockstep, black box (pay set privately by leadership), and eat what you kill (pay tied to your own collections), with most firms blending elements. The model shapes what a firm will pay a lateral, how fast that can change, and how much your book drives it.</p>",
        "sections": [
            {
                "h2": "Lockstep",
                "html": (
                    "<p>In a pure lockstep system, partners who made partner in the same year form a class and receive the same share, and pay rises with seniority. The gap between top and bottom is relatively small. Texas Bar Practice's compensation series notes the model fits large, established firms with strong institutional clients and cuts down on fights over credit.</p>"
                    "<p>The weakness is retention of top earners who could make more elsewhere. ABA Journal reporting in 2021 described a long-time lockstep firm moving to a modified system and noted that few large firms still use pure lockstep.</p>"
                    "<p><strong>For a lateral:</strong> the question is where on the ladder you come in, and how fast you move.</p>"
                ),
            },
            {
                "h2": "Modified lockstep",
                "html": (
                    "<p>Modified lockstep keeps seniority levels but lets a committee move partners up or down early and award bonuses from a discretionary pool. The goal is to reward business development, productivity, mentoring and management without abandoning the team model. It works best when partners trust the committee and the committee explains its expectations during the year.</p>"
                    "<p><strong>For a lateral:</strong> ask how many levels there are, how often partners move between them, and how large the discretionary pool is relative to the base.</p>"
                ),
            },
            {
                "h2": "Black box",
                "html": (
                    "<p>In a black box or closed system, the managing partner or a small committee sets each partner's pay with no published formula, and partners do not see what others earn. ABA Journal reporting has described firms defending closed systems as a way to pay top performers more without resentment, while open systems share pay figures among partners.</p>"
                    "<p><strong>For a lateral:</strong> you will not be able to compare your number to peers, so ask what drives decisions, who makes them, and how a lateral's first-year number is set and then reset.</p>"
                ),
            },
            {
                "h2": "Eat what you kill and origination-weighted models",
                "html": (
                    "<p>In eat what you kill, a partner's pay tracks the revenue she generates after a share of overhead. Some versions average collections over two to four years to smooth swings. Modified versions give origination credit to the partner who brought in the business even if others did the work, which can lead to disputes when several partners touched a new client.</p>"
                    "<p>The pure model rewards high producers but can discourage cross-selling and firm-building work like training and management.</p>"
                    "<p><strong>For a lateral:</strong> your portable book drives your pay most directly here. Ask how origination is credited and shared.</p>"
                ),
            },
            {
                "h2": "Hybrid systems",
                "html": (
                    "<p>Most firms do not fit one label. A firm may use seniority levels, weigh originations and working credit, and leave room for discretionary bonuses. When you hear a firm's model described in one word, ask what each part counts for and how a partner like you was treated in the last few years.</p>"
                ),
            },
            {
                "h2": "Equity and non-equity partners",
                "html": (
                    "<p>Equity partners own part of the firm and share in its profits. Non-equity, or salaried, partners carry the partner title but generally do not share profits. A 2025 Harvard Law School Center on the Legal Profession article described salaried partners as lacking the three key elements of equity: ownership, decision-making and profit sharing. In that center's survey, 77 percent of respondents said their firm had a salaried partner tier.</p>"
                    "<p>LPQs typically ask whether you are equity or non-equity, for what dates, and whether you are paid on a W-2 or a K-1. Answer precisely. A title that reads the same on a website can mean very different things inside two firms.</p>"
                ),
            },
            {
                "h2": "Capital contributions",
                "html": (
                    "<p>Equity partners are usually required to contribute capital. ABA Journal reporting has described partners commonly borrowing from the firm's bank to fund it, and firms returning capital in installments over years after a partner leaves rather than at departure. Reporting has also described firms holding back capital, clawing back bonuses, or limiting departing partners to their draws.</p>"
                    "<p><strong>For a lateral:</strong> ask how much capital the new firm requires, how and when it is paid in, how it is returned, and what you are owed back from your current firm and on what schedule. Signing bonuses are sometimes structured as loans forgiven over time to offset money a lateral leaves behind.</p>"
                ),
            },
            {
                "h2": "Questions to ask before you accept",
                "html": (
                    "<ul>"
                    "<li>How is my first-year number set, and is any part guaranteed?</li>"
                    "<li>When and how is it reset, and by whom?</li>"
                    "<li>How are origination and working credit split on shared clients?</li>"
                    "<li>Am I joining as equity or non-equity, and what is the path between them?</li>"
                    "<li>What capital do I contribute, and how is it returned if I leave?</li>"
                    "</ul>"
                ),
            },
            {
                "h2": "Sources",
                "html": _sources([TX_SERIES, TX_MOD, TX_EWYK, ABAJ_LOCKSTEP, ATL_BLACKBOX, ABAJ_CLOSED,
                                  HLS_SALARIED, WIKI_PARTNER, NALSC_ULPQ_FORM, ABAJ_CAPITAL, ABAJ_CLAWBACK]),
            },
        ],
        "faqs": [
            {"q": "What is lockstep compensation?",
             "a": "Partners who made partner in the same year receive the same share, and pay rises with seniority rather than individual business generation."},
            {"q": "What is black box compensation?",
             "a": "Leadership sets each partner's pay privately with no published formula, and partners do not see one another's pay."},
            {"q": "What is the difference between equity and non-equity partners?",
             "a": "Equity partners own part of the firm and share profits. Non-equity partners hold the title but generally do not share profits and have less say in firm decisions."},
            {"q": "Do I get my capital back when I leave?",
             "a": "Usually, under the terms of your partnership agreement, but often in installments over a period of years. Check your agreement for the schedule."},
            {"q": "Which model is best for a partner with a large book?",
             "a": "Models that weigh originations tend to reward a portable book most directly, but the details of how credit is split matter more than the label."},
        ],
        "related": ["/practices/", "/markets/", "/market-pulse/", "/about/", "/contact/"],
        "updated": UPDATED,
    },
    # ------------------------------------------------------------------ 6
    {
        "slug": "leaving-a-law-firm-group-move",
        "title": "Leaving a Law Firm as a Group: Duties and Timing",
        "meta": "How group and team moves work: fiduciary duties, ABA Opinions 99-414 and 489 on client notice, partnership agreement terms, staff, and the right sequence.",
        "h1": "Leaving a Law Firm as a Group: Duties, Timing and Sequence",
        "lead": "<p>Partners moving as a group may plan together, but under leading case law, while they are still partners they should not secretly solicit firm clients, recruit associates or staff, or take confidential firm information. After notice, clients decide who represents them, and ABA Formal Opinions 99-414 and 489 favor a joint notice from the departing lawyers and the firm.</p>",
        "sections": [
            {
                "h2": "Why group moves need more care",
                "html": (
                    "<p>A group move puts more clients, more lawyers and more revenue in play at once, and it is the kind of departure most likely to end in a dispute. The rules come from three places: the ethics rules, the fiduciary duties partners owe each other under state law, and your partnership agreement. Ethics opinions do not settle fiduciary questions, so a lawyer can follow the ethics rules and still face a fiduciary claim.</p>"
                ),
            },
            {
                "h2": "Fiduciary duties before you give notice",
                "html": (
                    "<p>New York case law is the most often cited. As summarized by the New York Legal Ethics Reporter, a 1995 decision of New York's highest court divides a departure into phases:</p>"
                    "<ul>"
                    "<li><strong>Before announcing.</strong> Partners may make logistical plans, such as finding space or talking to lenders, but secret pre-resignation solicitation of firm clients is actionable.</li>"
                    "<li><strong>After notice, before leaving.</strong> Departing partners may contact clients they served, and the firm may try to keep them. No one may mislead clients about their right to choose or disparage the other side.</li>"
                    "<li><strong>After departure.</strong> Former clients and employees are generally fair game, subject to the usual solicitation rules.</li>"
                    "</ul>"
                    "<p>A 2000 New York appellate decision found that two partners breached their duty by sending their new firm a confidential memo on department staff salaries and bonuses and by starting to recruit staff before giving notice. The same court found that discussing a joint move with each other, and taking their own desk files, was not a breach.</p>"
                    "<p>Other states follow similar principles with different details. Get your own counsel early.</p>"
                ),
            },
            {
                "h2": "What ABA Opinion 99-414 says",
                "html": (
                    "<p>ABA Formal Opinion 99-414 (1999) addresses notice to clients when a lawyer changes firms. As described in published summaries:</p>"
                    "<ul>"
                    "<li>Pre-departure notice should be limited to current clients whose active matters the lawyer is responsible for or plays a principal role in.</li>"
                    "<li>The lawyer should not urge clients to leave, though she may say she is willing and able to continue the work.</li>"
                    "<li>The notice must make clear that the client has the ultimate right to decide who handles the matter.</li>"
                    "<li>The lawyer must not disparage the firm.</li>"
                    "<li>Joint notice from the lawyer and the firm is the better course.</li>"
                    "</ul>"
                    "<p>The opinion also notes that agency, partnership, property and fiduciary law govern when clients may be told and which files a lawyer may take.</p>"
                ),
            },
            {
                "h2": "What ABA Opinion 489 adds",
                "html": (
                    "<p>ABA Formal Opinion 489 (Dec. 4, 2019) updated the guidance:</p>"
                    "<ul>"
                    "<li>Clients are not property. The client chooses counsel, subject to conflicts.</li>"
                    "<li>Both the departing lawyer and the firm must promptly inform affected clients, and a joint notice laying out the client's options is recommended. If they cannot quickly agree on one, either side may send its own notice, as long as it is not false or misleading.</li>"
                    "<li>The duty runs to clients with whom the lawyer had significant contact, meaning clients who would name the lawyer as one of their attorneys.</li>"
                    "<li>A firm may ask for a short notice period for an orderly transition, but cannot apply it so rigidly that it limits client choice, and once the firm knows of the departure it may not restrict prompt notice to clients.</li>"
                    "<li>During the transition the firm should not cut off resources the lawyer needs to serve clients, or reassign matters without client direction or an urgent need.</li>"
                    "<li>The departing lawyer may keep client contact information needed to run conflicts at the new firm, and must return or delete other confidential information that does not go with the client.</li>"
                    "</ul>"
                ),
            },
            {
                "h2": "Your partnership agreement",
                "html": (
                    "<p>Read it before anything else. Look for notice periods, provisions on capital return and unpaid distributions, any clawback terms, and non-solicitation language. ABA Model Rule 5.6 bars agreements that restrict a lawyer's right to practice after leaving, other than retirement benefit terms, but how far a provision is enforceable is a question of your state's law.</p>"
                ),
            },
            {
                "h2": "Associates and staff",
                "html": (
                    "<p>Do not recruit associates, paralegals or assistants, and do not share their pay or performance data with the new firm, while you are still a partner. After notice, the new firm can make its own offers, and each person decides independently. In practice, the new firm usually handles those conversations directly.</p>"
                ),
            },
            {
                "h2": "A typical sequence",
                "html": (
                    "<ol>"
                    "<li>Each partner in the group retains or consults counsel on duties and the partnership agreement.</li>"
                    "<li>The group agrees on a target firm and completes LPQs and conflicts privately, sharing only what each partner may share.</li>"
                    "<li>Offers are signed, with the new firm's conflicts cleared for the clients expected to move.</li>"
                    "<li>The partners give notice to firm leadership, ideally together and in writing.</li>"
                    "<li>The group and the firm try to agree on a joint client notice. If that fails quickly, each sends a fair, accurate notice.</li>"
                    "<li>Clients who choose to move give written direction for their files, and the firms cooperate on the transfer.</li>"
                    "<li>After departure, the new firm extends offers to associates and staff.</li>"
                    "</ol>"
                ),
            },
            {
                "h2": "Sources",
                "html": _sources([NYLE, GIBBS, LMICK, OP99, OP489, OP489_LERCH, OP489_PULL,
                                  ABA_R56, NALSC_ULPQ_FORM]),
            },
        ],
        "faqs": [
            {"q": "Can partners discuss a group move with each other before giving notice?",
             "a": "Generally yes. New York case law treats discussions among partners about a joint move as permitted, while secret client solicitation and staff recruiting before notice are not."},
            {"q": "Can I tell clients I am leaving before I tell my firm?",
             "a": "Opinion 99-414 allowed limited notice to clients you actively serve, but Opinion 489, some state opinions and case law favor telling the firm at the same time or first. Get advice before contacting any client."},
            {"q": "What is a joint notice?",
             "a": "A letter agreed by the departing lawyers and the firm that tells clients about the move and lets them choose to stay, follow the lawyers, or pick other counsel. ABA Opinion 489 recommends it."},
            {"q": "Can I bring my associates and assistant?",
             "a": "Not by recruiting them while you are a partner. After notice, the new firm may make its own offers and each person decides independently."},
            {"q": "Can my firm hold me to a long notice period?",
             "a": "Under Opinion 489, a firm may ask for a short notice period for an orderly transition but cannot apply it so rigidly that it limits a client's choice of counsel. State law and your agreement matter."},
            {"q": "What client information can I take?",
             "a": "Opinion 489 lets you keep client contact information needed for conflicts checks. Files go where each client directs, and other confidential firm information stays."},
        ],
        "related": ["/practices/", "/practices/mergers-acquisitions/", "/markets/", "/about/", "/contact/"],
        "updated": UPDATED,
    },
]


# Cross-link every guide to the others
for _g in GUIDES:
    _g['related'] = [p for p in _g['related'] if not p.startswith('/guides/')] + ['/guides/%s/' % x['slug'] for x in GUIDES if x is not _g]
