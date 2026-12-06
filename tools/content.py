# Builds src/main/resources/assets/personnel/content.json from Frek's HRM lecture notes (Lectures 5, 7, 8 and 10).
# Every question, model answer and glossary line is taken from those notes; nothing is added from outside them.
# Run: python3 tools/content.py src/main/resources/assets/personnel/content.json
import collections
import json
import sys

TOPICS, TERMS, CH = {}, {}, []
L5, L7, L8, L10 = "HRM Lecture 5", "HRM Lecture 7", "HRM Lecture 8", "HRM Lecture 10"


def topic(id, name, rule, src, on):
    TOPICS[id] = {"name": name, "rule": rule, "src": src, "on": on}


def term(id, names, d):
    TERMS[id] = {"names": names, "def": d}


def idea(label, *any):
    return {"idea": label, "any": list(any)}


def trap(any, why, skill=None, veto=False):
    t = {"any": any, "why": why}
    if skill: t["skill"] = skill
    if veto: t["veto"] = True
    return t


def C(id, topic, level, ask, need, answer, src, **kw):
    c = {"id": id, "topic": topic, "level": level, "ask": ask, "need": need, "answer": answer, "src": src}
    c.update(kw)
    CH.append(c)


ORES = ["mine:*_ore", "mine:ancient_debris"]
STONE = ["mine:stone", "mine:dirt", "mine:grass_block", "mine:sand", "mine:gravel", "mine:log", "mine:cobblestone", "mine:netherrack"]
UNDEAD = ["kill:zombie", "kill:husk", "kill:drowned", "kill:skeleton", "kill:stray", "kill:bogged", "kill:zombie_villager"]

# ---------------------------------------------------------------- topics
topic("pm", "Performance management",
      "A continuous process of identifying, measuring and developing the performance of individuals and teams, aligned with the organisation's strategic goals (Aguinis & Pierce, 2008). It has a development purpose and a management purpose, and matters to the organisation and to the individual.",
      L5, ["dawn", "sleep"] + STONE)
topic("smart", "SMART objectives",
      "Targets set in performance management interviews should be Specific (state the result), Measurable (how much), Attainable (not too tough or too easy), Relevant (to what's to be achieved) and Timely (deadlines and milestones).",
      L5, STONE + ["dawn"])
topic("appraisal", "Appraisal & 360° feedback",
      "Appraisal is the systematic evaluation of an individual's performance on the job and potential for development. It reviews work behaviour, informs promotion and pay decisions, and is part of career planning. 360-degree feedback gathers ratings from many sources. Netflix uses the Keeper Test.",
      L5, UNDEAD + ["kill:spider", "kill:cave_spider", "sleep"])
topic("methods", "Methods of appraisal",
      "Attribute approach (traits, e.g. a graphic rating scale), comparative approach (ranking, forced distribution), behavioural approach (critical incident method) and results approach (management by objectives). Plus the limitations of appraisal and Deloitte's project-by-project feedback.",
      L5, UNDEAD + ["kill:creeper", "kill:slime"])
topic("reward", "Reward management",
      "Rewarding people fairly, equitably and consistently in line with their value to the organisation, to help it achieve its strategic goals (Armstrong, 2006). How do we value people, and how do we reward them on that value? Reward systems attract, retain and motivate staff.",
      L7, ORES + ["mine:emerald_ore", "dawn"])
topic("pay", "Setting base pay",
      "Two broad ways to set base pay: market rate analysis looks outward at what similar jobs get in the industry; job evaluation looks inward at the relative value of jobs (analytical: points-based and job matching; non-analytical: HR ranks jobs by subjective judgement).",
      L7, ORES)
topic("prp", "Performance-related pay",
      "PRP links individual reward to performance, assuming money linked to performance motivates. It is merit-based (a superior's judgement) or goal-based (agreed or imposed objectives). It suits jobs where individual performance can be measured and the person controls the outcome.",
      L7, ORES + ["kill:pillager", "kill:vindicator", "kill:evoker"])
topic("emotional", "Emotional labour",
      "The management of feeling to create a publicly observable facial and bodily display, sold for a wage. Surface vs deep acting, the three factors of high-EL jobs, how employers manage EL, why it matters, and its positive and negative experiences.",
      L8, ["lowhp", "death", "kill:creeper", "kill:witch", "kill:phantom"])
topic("aesthetic", "Aesthetic labour & lookism",
      "Employers mobilise, develop and commodify the embodied capacities and attributes workers bring (style, accent, attractiveness) into 'skills' that produce a style of service. The lookism debate, its advocates and critics, and the Equality Act 2010.",
      L8, ["kill:enderman", "kill:witch", "dim:the_end", "biome:*"])
topic("global", "Globalisation & IHRM",
      "Globalisation is international economic integration, driven by technology (transport and ICTs) and government action (liberalisation). IHRM is how multinational companies manage people across international boundaries, not just expatriates, and it brings its own complexities.",
      L10, ["biome:*", "dim:overworld", "dim:the_nether"])
topic("staffing", "Ethnocentric, polycentric, geocentric",
      "Three approaches to structuring international organisations. Ethnocentric: home-country HR practices in subsidiaries. Polycentric: follow local practice and employ locals. Geocentric: hire the right person from anywhere, building an internationalised management cadre.",
      L10, ["biome:*", "dim:the_nether", "dim:the_end"])
topic("intl", "International HR challenges",
      "HR limitations in international organisations: ethics and CSR, pay and benefits, trade unions, and training and development. Global diversity in HRM practice comes from institutional and cultural variations.",
      L10, ["biome:*", "kill:piglin", "kill:zombified_piglin", "kill:blaze", "kill:ghast", "kill:wither_skeleton"])

# ---------------------------------------------------------------- glossary
term("pm", ["performance management"], "a continuous process of identifying, measuring and developing the performance of individuals and teams, aligned with the organisation's strategic goals (Aguinis & Pierce, 2008).")
term("dev_purpose", ["development purpose"], "the half of performance management about improving performance: development needs, training opportunities and action plans.")
term("mgmt_purpose", ["management purpose"], "the half of performance management about decisions on pay rises, bonuses, promotions, careers and responsibilities.")
term("smart", ["smart", "smart objectives"], "Specific, Measurable, Attainable, Relevant, Timely: how individual targets are set.")
term("appraisal", ["appraisal", "performance appraisal"], "the systematic evaluation of an individual's performance on the job and potential for development.")
term("360", ["360 degree feedback", "360 feedback", "multi rater"], "appraisal that collects data from a variety of sources, to overcome the drawbacks of line-manager-only systems.")
term("keeper", ["keeper test"], "Netflix: would the company fight to keep this person if they left tomorrow? If not, Netflix parts ways.")
term("attribute", ["attribute approach"], "appraising how far people have traits (initiative, leadership…) seen as key to the company's success.")
term("grs", ["graphic rating scale", "graphic rating"], "an attribute-approach tool: rate the person on a set of traits.")
term("comparative", ["comparative approach"], "appraising by comparing an individual's performance with that of others.")
term("ranking", ["ranking"], "a comparative method: putting people in order of performance.")
term("forced", ["forced distribution", "forced ranking"], "a comparative method: predetermined percentages of ratees are put into each performance category.")
term("behavioural", ["behavioural approach"], "appraising the behaviours an employee must show to be effective, linked to the organisation's desired results.")
term("cim", ["critical incident", "critical incidents"], "a behavioural method: the manager logs good and bad examples of work behaviour and discusses them every 6 months.")
term("results", ["results approach"], "appraising against results, e.g. management by objectives.")
term("mbo", ["management by objectives", "mbo"], "a results method: management sets specific measurable goals with the employee and discusses progress towards them.")
term("reward_mgmt", ["reward management"], "strategies and policies to reward people fairly, equitably and consistently in line with their value to the organisation (Armstrong, 2006).")
term("market", ["market rate", "market rates", "market rate analysis"], "setting pay by what's usually offered for a similar job in the industry (external).")
term("job_eval", ["job evaluation"], "a systematic way of deciding the relative importance of different jobs (internal).")
term("analytical", ["analytical"], "job evaluation that breaks jobs down: points-based systems and job matching.")
term("non_analytical", ["non analytical"], "job evaluation where HR ranks jobs by subjective judgement.")
term("points", ["points based", "points system"], "analytical job evaluation: break a job into key factors and give points for each.")
term("job_matching", ["job matching"], "analytical job evaluation: match the content of a role to generic role profiles.")
term("prp", ["performance related pay", "prp"], "linking individual reward to performance, assuming financial reward motivates.")
term("merit", ["merit based", "merit"], "PRP where a superior judges the subordinate's performance (usually yearly, at appraisal).")
term("goal_based", ["goal based"], "PRP where reward depends on meeting specific agreed (or imposed) objectives.")
term("el", ["emotional labour", "emotional labor"], "the management of feeling to create a publicly observable facial and bodily display, sold for a wage.")
term("surface", ["surface acting"], "changing outward expressions and faking or suppressing emotions to follow the emotion 'rules'.")
term("deep", ["deep acting"], "trying to actually feel the emotions the rules ask for.")
term("al", ["aesthetic labour", "aesthetic labor"], "workers' embodied capacities and attributes, developed and commodified by employers to produce a 'style' of service.")
term("lookism", ["lookism"], "employment discrimination centred on employee appearance.")
term("hybrid", ["hybrid workers", "hybrid worker"], "worker-consumers: staff hired because they'll buy into the brand.")
term("equality", ["equality act"], "the Equality Act 2010, which aims to stop appearance-based discrimination like this.")
term("globalisation", ["globalisation", "globalization", "internationalisation"], "a process of international economic integration: buying and selling across the world easily.")
term("ihrm", ["ihrm", "international hrm", "international human resource management"], "how multinational companies manage people across international boundaries.")
term("mnc", ["multinational", "mnc", "mncs"], "a multinational company: operates across national boundaries.")
term("expat", ["expatriate", "expatriates", "expat", "expats"], "an employee sent to work in another country.")
term("ethno", ["ethnocentric"], "using home-country HR practices and policies in foreign subsidiaries.")
term("poly", ["polycentric"], "following the practices of the host country and employing locals.")
term("geo", ["geocentric"], "hiring the right person from anywhere, so management becomes internationalised.")
term("ict", ["icts", "ict", "information and communication technologies"], "information and communication technologies: with transport, the two technology drivers of globalisation.")
term("liberalisation", ["liberalisation", "liberalization"], "opening up global trade and economic systems: a government driver of globalisation.")
term("csr", ["corporate social responsibility", "csr"], "a firm's ethical responsibilities; standards vary across countries and cultures.")
term("collective", ["collective bargaining"], "unions negotiating pay and conditions for workers; harder across different labour laws.")
term("institutional", ["institutional variations", "institutional"], "differences in labour law, tax, employment regulation, wages and cost of living.")
term("cultural", ["cultural variations", "cultural"], "differences in values, norms and beliefs that shape management, motivation and communication.")

# ================================================================ Lecture 5: performance management
C("pm_def", "pm", 1, "How do Aguinis & Pierce (2008) define performance management? Give the gist.",
  [idea("a continuous process", "continuous", "ongoing", "continual", "constant"),
   idea("identifying, measuring and developing performance", "identify", "identifying", "measure", "measuring", "develop", "developing"),
   idea("aligned with the organisation's strategic goals", "strategic", "strategy", "goals", "aligned", "align", "aims of the organisation", "organisation's goals")],
  "A continuous process of identifying, measuring and developing the performance of individuals and teams, and aligning it with the strategic goals of the organisation.",
  L5, hint="Three parts: how often it happens, what it does to performance, and what it lines performance up with.",
  cloze="Performance management is a [continuous] process of identifying, measuring and developing performance, aligned with strategic goals.",
  next=["pm_two"])
C("pm_two", "pm", 1, "Performance management has two purposes. Name them.",
  [idea("development purpose", "development", "developmental", "develop"),
   idea("management purpose", "management", "managerial", "administrative")],
  "A development purpose and a management purpose.", L5,
  hint="One is about growing the person, the other is about decisions made about them.",
  next=["pm_devp", "pm_mgmtp"])
C("pm_devp", "pm", 2, "What does the development purpose of performance management involve?",
  [idea("improving performance", "improve", "improving", "improvement", "better"),
   idea("discussing development needs", "development needs", "needs", "discuss"),
   idea("identifying training opportunities", "training", "train"),
   idea("planning action", "action", "plan", "planning")],
  "Improving performance by discussing development needs, identifying training opportunities and planning action.",
  L5, min=2, extra=["pay rises", "promotions"],
  traps=[trap(["pay rise", "bonus", "bonuses", "promotion", "promotions"], "Pay rises, bonuses and promotions are the management purpose. The development purpose is about improving performance: needs, training and action plans.", "purposes")])
C("pm_mgmtp", "pm", 2, "Give two kinds of decision the management purpose of performance management is used for.",
  [idea("pay rises", "pay", "pay rise", "salary", "raise"),
   idea("bonuses", "bonus", "bonuses"),
   idea("promotions", "promotion", "promote", "promotions"),
   idea("careers", "career", "careers"),
   idea("work responsibilities", "responsibilities", "responsibility", "duties")],
  "Decisions about pay rises, bonuses, promotions, careers and work responsibilities.", L5, min=2,
  traps=[trap(["training"], "Training opportunities belong to the development purpose. The management purpose is about decisions: pay, bonuses, promotions, careers, responsibilities.", "purposes")])
C("pm_mgmt_id", "pm", 2, "A manager uses this year's review to decide who gets a bonus and who is promoted. Which purpose of performance management is that?",
  [["management", "management purpose", "managerial", "administrative"]],
  "The management purpose.", L5,
  apply="After the review meeting, Sam's boss uses the notes to decide Sam's pay rise. Which purpose of performance management is this serving?",
  traps=[trap(["development", "developmental"], "Development is about improving performance through needs, training and action plans. Pay and promotion decisions are the management purpose.", "purposes", veto=True)])
C("pm_dev_id", "pm", 2, "In a review, an employee and manager agree which training course will help them improve. Which purpose of performance management is that?",
  [["development", "development purpose", "developmental"]],
  "The development purpose.", L5,
  apply="Mia and her line manager spend her review discussing gaps in her skills and booking a training course. Which purpose is this?",
  traps=[trap(["management", "managerial", "administrative"], "Management purpose decisions are about pay, bonuses and promotion. Discussing needs and training is the development purpose.", "purposes", veto=True)])
C("pm_org", "pm", 2, "Why is performance management important from the organisation's perspective? Give two reasons.",
  [idea("establishes objectives for teams and individuals", "objectives", "objective", "targets", "goals"),
   idea("improves performance", "improve", "improves", "improvement", "performance"),
   idea("holds people to account", "account", "accountable", "accountability", "responsible")],
  "It establishes objectives for teams and individuals, improves performance, and holds people to account.",
  L5, min=2, hint="Think targets, results and responsibility.", next=["pm_ind"])
C("pm_ind", "pm", 2, "Why is performance management important from the individual's perspective? Give two reasons.",
  [idea("answers questions like what's expected", "expected", "expectations", "expect", "questions", "what to achieve", "trying to achieve"),
   idea("improves their performance and productivity", "productivity", "productive", "improve", "improves", "performance"),
   idea("enhances motivation, satisfaction and commitment", "motivation", "motivated", "motivate", "satisfaction", "satisfied", "commitment", "committed")],
  "It answers their questions (what's expected and what they're trying to achieve), improves their performance and productivity, and enhances their motivation, satisfaction and commitment.",
  L5, min=2)

# ---------------------------------------------------------------- SMART
C("smart_s", "smart", 1, "In SMART objectives, what does the S stand for?", [["specific"]], "Specific: clearly state the desired result.", L5,
  cloze="A SMART objective is [specific]: it clearly states the desired result.", next=["smart_m"])
C("smart_m", "smart", 1, "In SMART objectives, what does the M stand for?", [["measurable", "measureable"]], "Measurable: it answers 'how much'.", L5,
  cloze="A SMART objective is [measurable]: it answers 'how much'.", next=["smart_a"])
C("smart_a", "smart", 1, "In SMART objectives, what does the A stand for?", [["attainable", "achievable"]], "Attainable: not too tough or too easy.", L5,
  cloze="A SMART objective is [attainable]: not too tough or too easy.", next=["smart_r"])
C("smart_r", "smart", 1, "In SMART objectives, what does the R stand for?", [["relevant"]], "Relevant: to what's to be achieved.", L5,
  cloze="A SMART objective is [relevant] to what's to be achieved.", next=["smart_t"])
C("smart_t", "smart", 1, "In SMART objectives, what does the T stand for?", [["timely", "time bound", "timebound", "time based"]], "Timely: it reflects deadlines and milestones.", L5,
  cloze="A SMART objective is [timely]: it reflects deadlines and milestones.", next=["smart_all"])
C("smart_all", "smart", 2, "Spell out all five words of SMART, in order.",
  [["specific"], ["measurable", "measureable"], ["attainable", "achievable"], ["relevant"], ["timely", "time bound", "timebound"]],
  "Specific, Measurable, Attainable, Relevant, Timely.", L5, order=True)
C("smart_when", "smart", 2, "When are SMART targets usually set, according to Lecture 5?",
  [idea("in performance management interviews", "interview", "interviews", "performance management", "review", "appraisal")],
  "Individual targets are set during performance management interviews.", L5)
C("smart_attain_why", "smart", 2, "What does 'attainable' rule out when setting an objective?",
  [idea("too tough", "tough", "hard", "difficult", "impossible"), idea("too easy", "easy")],
  "It shouldn't be too tough or too easy.", L5)
C("smart_diag_m", "smart", 3, "'Sell more this year.' Which SMART letter does this target fail most clearly? Name the word.",
  [["measurable", "measureable", "specific"]],
  "Measurable (it doesn't say how much); it isn't very specific either.", L5,
  apply="A manager sets Leo the target 'do more'. Which SMART word does this break most obviously?")
C("smart_diag_t", "smart", 3, "'Sell 40 extra units.' Which SMART word is missing?",
  [["timely", "time bound", "timebound", "deadline", "deadlines"]],
  "Timely: there's no deadline or milestone.", L5,
  apply="Priya's objective is 'Answer 200 customer emails.' What's missing to make it SMART?")

# ---------------------------------------------------------------- Appraisal
C("ap_def", "appraisal", 1, "Define performance appraisal.",
  [idea("systematic evaluation", "systematic", "evaluation", "evaluate", "assess", "assessment"),
   idea("of performance on the job", "performance", "job"),
   idea("and potential for development", "potential", "development", "develop")],
  "The systematic evaluation of an individual with respect to their performance on the job and their potential for development.",
  L5, min=2, hint="It evaluates two things: what they do now and what they could become.", next=["ap_three"])
C("ap_three", "appraisal", 2, "Name two of the three parts (purposes) of an appraisal.",
  [idea("review work-related behaviour", "behaviour", "behavior", "review"),
   idea("make promotion and salary decisions", "promotion", "salary", "pay"),
   idea("part of the career planning process", "career", "planning")],
  "Reviewing their work-related behaviour, making promotion and salary decisions, and being part of the career planning process.", L5, min=2)
C("ap_career", "appraisal", 1, "Appraisal is part of which planning process?",
  [["career planning", "career"]], "The career planning process.", L5,
  cloze="Appraisal is part of the [career] planning process.")
C("ap_360", "appraisal", 1, "What is it called when an appraisal collects ratings from many sources, not just the line manager?",
  [["360", "360 degree", "multi rater", "multi source", "multisource"]],
  "360-degree feedback (multi-rater or multi-source appraisal).", L5, next=["ap_360_why"],
  cloze="Collecting appraisal data from a variety of sources is called [360] degree feedback.")
C("ap_360_why", "appraisal", 2, "Why is 360-degree feedback used?",
  [idea("to overcome the drawbacks of traditional line-manager-based systems", "line manager", "manager", "traditional", "disadvantages", "disadvantage", "drawbacks", "overcome", "bias"),
   idea("by collecting data from a variety of sources", "variety", "sources", "many people", "different people", "multiple", "several")],
  "It collects data from a variety of sources, to overcome the disadvantages of traditional line-manager-based systems.", L5)
C("ap_keeper", "appraisal", 1, "What does Netflix call its unusual evaluation process?",
  [["keeper test", "keeper"]], "The Keeper Test.", L5, next=["ap_keeper_q"],
  cloze="Netflix evaluates staff with the [Keeper] Test.")
C("ap_keeper_q", "appraisal", 2, "What is the key question managers ask in Netflix's Keeper Test?",
  [idea("if they left tomorrow", "left", "leave", "leaving", "quit", "resign"),
   idea("would the company fight to keep them", "fight", "keep", "keeping", "retain")],
  "If this person left tomorrow, would the company fight to keep them?", L5, next=["ap_keeper_no"])
C("ap_keeper_no", "appraisal", 2, "In the Keeper Test, what happens if the answer is no, and what is the aim?",
  [idea("Netflix parts ways and hires someone else", "part ways", "parts ways", "let go", "fire", "fired", "dismiss", "hire someone", "replace", "leave", "lose"),
   idea("to keep a consistently high-performing team", "high performing", "high performance", "strong", "best", "top")],
  "Netflix parts ways and hires someone else, so the team stays consistently high-performing by keeping only strong contributors.", L5)

# ---------------------------------------------------------------- Methods of appraisal
C("me_four", "methods", 1, "Name the four approaches (methods) of appraisal.",
  [["attribute"], ["comparative", "comparison"], ["behavioural", "behavioral", "behaviour", "behavior"], ["results", "result"]],
  "The attribute, comparative, behavioural and results approaches.", L5, min=4,
  hint="Traits, other people, actions, outcomes.")
C("me_attr", "methods", 1, "Which appraisal approach rates people on traits such as initiative and leadership?",
  [["attribute", "attribute approach"]], "The attribute approach.", L5,
  apply="Staff are scored 1–5 on initiative, leadership and reliability on a graphic rating scale. Which approach is this?",
  traps=[trap(["behavioural", "behavioral"], "The behavioural approach looks at what someone does (e.g. critical incidents). Rating traits like initiative is the attribute approach.", "approaches", veto=True)],
  next=["me_grs"])
C("me_grs", "methods", 2, "Give an example of an attribute-approach appraisal tool.",
  [["graphic rating", "rating scale", "graphic"]], "A graphic rating (performance) scale.", L5,
  cloze="An example of the attribute approach is a [graphic rating] scale.")
C("me_comp", "methods", 1, "Which appraisal approach compares an individual's performance with that of others?",
  [["comparative", "comparative approach", "comparison", "compare"]], "The comparative approach.", L5,
  apply="A manager lines up all ten sales staff from best to worst. Which appraisal approach is that?",
  traps=[trap(["results"], "The results approach looks at goals met (e.g. MBO). Ranking people against each other is the comparative approach.", "approaches", veto=True)],
  next=["me_comp_ex"])
C("me_comp_ex", "methods", 2, "Give two examples of the comparative approach.",
  [idea("ranking", "ranking", "rank"), idea("forced distribution", "forced distribution", "forced ranking", "forced")],
  "Ranking and the forced distribution method.", L5, next=["me_forced"])
C("me_forced", "methods", 2, "How does the forced distribution method work?",
  [idea("predetermined percentages", "percentage", "percentages", "predetermined", "set proportion", "quota", "quotas", "fixed"),
   idea("put into performance categories", "categories", "category", "groups", "bands")],
  "The employer puts predetermined percentages of ratees into performance categories.", L5, next=["me_forced_use"])
C("me_forced_use", "methods", 3, "What is forced ranking used to identify?",
  [idea("who gets training, promotion and financial incentives", "training", "promotion", "promotions", "incentives", "bonus", "financial"),
   idea("bottom performers to help or fire", "bottom", "worst", "low performers", "poor performers", "fire", "help")],
  "Who should be given training, promotions and financial incentives, and the bottom performers to help or fire.", L5, min=1)
C("me_beh", "methods", 1, "Which appraisal approach defines the behaviours an employee must show to be effective in the job?",
  [["behavioural", "behavioral", "behavioural approach"]], "The behavioural approach.", L5,
  traps=[trap(["attribute"], "The attribute approach rates traits. Defining the behaviours needed to be effective, linked to results, is the behavioural approach.", "approaches", veto=True)],
  next=["me_cim"])
C("me_beh_link", "methods", 2, "In the behavioural approach, what must the behaviours always link to?",
  [idea("desired results for the organisation", "results", "result", "outcomes", "organisation's goals")],
  "They must always link to the desired results for the organisation to achieve in its business environment.", L5)
C("me_cim", "methods", 2, "Describe the critical incident method.",
  [idea("the manager keeps a log", "log", "record", "diary", "note", "notes", "keeps"),
   idea("of positive and negative examples of behaviour", "positive", "negative", "good", "bad", "examples", "incidents"),
   idea("discussed every 6 months", "6 months", "six months", "meet", "discuss", "twice")],
  "The manager keeps a log of positive and negative examples (critical incidents) of a subordinate's work behaviour; every 6 months they meet to discuss performance using them.",
  L5, min=2, next=["me_cim_id"])
C("me_cim_id", "methods", 3, "Which appraisal method is this?",
  [["critical incident", "critical incidents"]], "The critical incident method (behavioural approach).", L5,
  apply="Jo's supervisor jots down each time Jo handles a customer brilliantly or badly, and they go through the list together twice a year. Which method?",
  traps=[trap(["management by objectives", "mbo"], "MBO sets measurable goals and tracks progress. A log of good and bad behaviour examples is the critical incident method.", "approaches", veto=True)])
C("me_res", "methods", 1, "Give the main example of the results approach to appraisal.",
  [["management by objectives", "mbo"]], "Management by objectives (MBO).", L5,
  cloze="An example of the results approach is management by [objectives].", next=["me_mbo"])
C("me_mbo", "methods", 2, "How does management by objectives work?",
  [idea("specific measurable goals are set", "goals", "goal", "objectives", "targets", "measurable", "specific"),
   idea("progress towards them is discussed", "progress", "discuss", "review", "check")],
  "Management sets specific measurable goals with the employee and discusses their progress towards those goals.", L5)
C("me_res_id", "methods", 3, "Which appraisal approach is this?",
  [["results", "result", "results approach", "management by objectives", "mbo"]], "The results approach (management by objectives).", L5,
  apply="Each quarter, Ana and her manager agree three measurable targets and later check how far she got. Which approach is this?",
  traps=[trap(["comparative"], "Nobody is compared with anyone else here: measurable goals and progress against them is the results approach (MBO).", "approaches", veto=True)])
C("me_limits", "methods", 2, "Give two limitations of performance appraisals from Lecture 5.",
  [idea("issues in objective setting", "objective setting", "objectives", "setting objectives"),
   idea("lack of measurements", "measurement", "measurements", "measure"),
   idea("depends on line manager capability", "line manager", "manager", "capability"),
   idea("only an annual assessment", "annual", "once a year", "yearly"),
   idea("clarity of purpose", "clarity", "purpose", "unclear")],
  "Issues in objective setting, lack of measurements, dependence on line manager capability, being only an annual assessment, and clarity of purpose.",
  L5, min=2)
C("me_deloitte", "methods", 2, "What did Deloitte do instead of traditional appraisals?",
  [idea("feedback project by project", "project", "projects")],
  "Managers give feedback on a project-by-project basis.", L5, next=["me_deloitte_adv"],
  cloze="Deloitte's managers now give feedback after each [project] instead of a yearly rating.")
C("me_deloitte_adv", "methods", 3, "What is the advantage of Deloitte's approach?",
  [idea("objectives can change with business needs", "change", "changing", "flexible", "business needs"),
   idea("people focus on making a difference, not a number", "difference", "number", "rating", "score")],
  "Objectives can change regularly with business needs, and employees focus on what they need to do to make a difference rather than fixating on a number.", L5, min=1)

# ================================================================ Lecture 7: reward management
C("rw_def", "reward", 1, "Armstrong (2006) says reward management rewards people in three ways. Name two of them.",
  [idea("fairly", "fair", "fairly"), idea("equitably", "equitable", "equitably", "equity"), idea("consistently", "consistent", "consistently")],
  "Fairly, equitably and consistently, in accordance with their value to the organisation.", L7, min=2, next=["rw_def_value"])
C("rw_def_value", "reward", 2, "According to Armstrong (2006), people are rewarded in accordance with what, and to help the organisation do what?",
  [idea("their value to the organisation", "value", "worth"),
   idea("achieve its strategic goals", "strategic", "goals", "strategy")],
  "In accordance with their value to the organisation, to help it achieve its strategic goals.", L7)
C("rw_two_q", "reward", 2, "What are the two fundamental questions of reward management?",
  [idea("how do we value people?", "value"), idea("how do we reward them based on that value?", "reward")],
  "How do we value people? And how are we to reward them based on that value?", L7)
C("rw_why", "reward", 1, "Why do reward systems exist? Give the three reasons.",
  [idea("to attract staff", "attract", "recruit", "recruitment"), idea("to retain staff", "retain", "retention", "keep"),
   idea("to motivate staff", "motivate", "motivation", "motivated")],
  "To attract, retain and motivate staff.", L7, min=3, hint="Get them in, keep them, and get the best out of them.")
C("rw_examples", "reward", 1, "Give two examples of rewards from Lecture 7 (other than basic pay).",
  [idea("flexitime", "flexitime", "flexible"), idea("bonus schemes", "bonus", "bonuses"), idea("company cars", "car", "cars"),
   idea("life insurance", "insurance"), idea("private medical care", "medical", "healthcare", "health"), idea("recognition", "recognition", "recognise", "praise")],
  "Flexitime, bonus schemes, company cars, life insurance, private medical care and recognition.", L7, min=2)
C("rw_jl", "reward", 2, "Which employers' reward is given in Lecture 7 as an example, and what was it?",
  [idea("John Lewis and Waitrose", "john lewis", "waitrose"), idea("free food over winter", "food", "free")],
  "John Lewis and Waitrose offered staff free food over winter.", L7)
C("rw_challenges", "reward", 2, "Reward management has to balance three sets of interests. Whose?",
  [idea("the employee's", "employee", "employees", "worker", "individual"), idea("the organisation's", "organisation", "organization", "company", "employer"),
   idea("other employees' (perceived as fair)", "other employees", "others", "colleagues", "coworkers", "co workers", "fair")],
  "The interests of the employee, of the organisation, and of other employees (it must be perceived as fair).", L7, min=3)
C("rw_motiv", "reward", 3, "Does research agree that pay is a motivator?",
  [idea("no: there's a lack of consensus", "no consensus", "lack of consensus", "consensus", "disagree", "mixed", "not agree", "unclear", "no agreement", "debated", "divided", "no")],
  "No. Many managers believe pay motivates, but research lacks consensus on pay or reward as a motivator.", L7,
  traps=[trap(["yes"], "Many managers believe it does, but the lecture stresses a lack of consensus in research.", "motivation")])

# ---------------------------------------------------------------- base pay
C("bp_two", "pay", 1, "What are the two broad ways to set base pay rates?",
  [idea("market rates", "market", "market rate"), idea("job evaluation", "job evaluation", "evaluation", "job eval")],
  "Market rates and job evaluation.", L7, next=["bp_ext"])
C("bp_ext", "pay", 2, "Which way of setting base pay looks outward (external), and which looks inward (internal)?",
  [idea("external: market rates", "market"), idea("internal: job evaluation", "evaluation", "job eval")],
  "Market rates focus on the external; job evaluation focuses on the internal.", L7, order=True,
  traps=[trap(["job evaluation is external", "market rates are internal", "market rate is internal", "market is internal"], "It's the other way round: market rates look outside the organisation, job evaluation looks inside.", "payways", veto=True)])
C("bp_market", "pay", 1, "In market rate analysis, what is reward based on?",
  [idea("what's usually offered for a similar job in the industry", "similar", "industry", "other companies", "other organisations", "elsewhere", "competitors", "same job")],
  "On what is usually offered for a similar job in the industry.", L7, next=["bp_sources"])
C("bp_sources", "pay", 2, "Give two sources of data for market rate analysis.",
  [idea("published surveys", "survey", "surveys"), idea("consultants", "consultant", "consultants"), idea("job advertisements", "advert", "adverts", "advertisements", "advertisement", "ads", "job ads")],
  "Published surveys, consultants and job advertisements.", L7, min=2)
C("bp_market_pro", "pay", 2, "Give two benefits of setting pay by market rates.",
  [idea("competitive with other organisations", "competitive", "compete"), idea("can be simple", "simple", "easy"), idea("flexible", "flexible", "flexibility")],
  "Pay is competitive with other organisations, it can be a simple system, and it's flexible.", L7, min=2)
C("bp_market_con", "pay", 3, "Give two critiques of market rate analysis.",
  [idea("lacks transparency, seen as unfair, perpetuates inequality", "transparency", "transparent", "unfair", "inequality"),
   idea("the data may be unreliable or inaccessible", "reliable", "reliability", "accessible", "data"),
   idea("looks only at pay, not overall rewards", "just pay", "only pay", "overall", "total reward", "benefits"),
   idea("ignores how important the role is to the company", "important", "importance", "value of the role")],
  "It lacks transparency (so can seem unfair and perpetuate inequality), the data may not be reliable or accessible, it looks only at pay rather than overall rewards, and it ignores how important a role is to the company.",
  L7, min=2)
C("bp_je_aim", "pay", 1, "What is the aim of job evaluation?",
  [idea("systematically determine", "systematic", "systematically", "method"), idea("the relative importance of different jobs", "relative", "importance", "value", "compare")],
  "A method of determining, on a systematic basis, the relative importance of a number of different jobs.", L7, next=["bp_je_q"])
C("bp_je_q", "pay", 2, "Job evaluation tries to answer three questions. Give two.",
  [idea("what is the job's relative value?", "relative value", "value of the job", "relative", "worth"),
   idea("how can its value be determined?", "determined", "determine", "how can", "measure"),
   idea("how can this be done fairly / accepted as fair?", "fair", "accepted", "acceptable")],
  "What is the relative value of the job to the organisation? How can its value be determined? How can this be done in a way most employees accept as fair?",
  L7, min=2)
C("bp_je_types", "pay", 1, "What are the two kinds of job evaluation method?",
  [idea("analytical", "analytical", "analytic"), idea("non-analytical", "non analytical", "nonanalytical", "non analytic")],
  "Analytical and non-analytical.", L7, next=["bp_points"])
C("bp_points", "pay", 2, "Name the two analytical job evaluation methods.",
  [idea("points-based systems", "points", "point"), idea("job matching", "matching", "match")],
  "Points-based systems and job matching.", L7, next=["bp_points_how"])
C("bp_points_how", "pay", 2, "How does a points-based job evaluation system work?",
  [idea("breaks the job into key factors", "factors", "factor", "break", "breaks"), idea("gives points for each factor", "points", "score")],
  "It breaks jobs down into key factors and gives points for each factor.", L7)
C("bp_match_id", "pay", 3, "Which job evaluation method is this?",
  [["job matching", "matching"]], "Job matching (analytical).", L7,
  apply="HR compares what a new role involves with a set of generic role profiles to decide its grade. Which method is this?",
  traps=[trap(["non analytical"], "Non-analytical is ranking by subjective judgement. Matching a role to generic role profiles is job matching, an analytical method.", "eval", veto=True)])
C("bp_nonan_id", "pay", 3, "Which kind of job evaluation is this?",
  [["non analytical", "nonanalytical", "non analytic"]], "Non-analytical job evaluation.", L7,
  apply="HR simply puts all the jobs in order of importance based on their own judgement. Which kind of job evaluation is this?",
  traps=[trap(["market"], "Market rates look outside the organisation. HR ranking jobs by their own judgement is non-analytical job evaluation.", "payways", veto=True)])
C("bp_je_pro", "pay", 2, "Give a benefit of job evaluation.",
  [idea("fairer, more transparent systems", "fair", "fairer", "transparent", "transparency"),
   idea("value based on what the role contributes", "contributes", "contribution", "contribute", "role")],
  "It can arrive at fairer and more transparent systems, with value based on what the role contributes to the organisation.", L7, min=1)
C("bp_je_con", "pay", 3, "Give two critiques of job evaluation.",
  [idea("mistrust if introduced to an existing organisation", "mistrust", "distrust", "trust", "existing"),
   idea("may not reflect the demands of a job", "demands", "reflect", "accurately"),
   idea("still needs to consider the market rate", "market")],
  "Employees may mistrust it if it's introduced to an existing organisation, it's argued not to reflect a job's demands accurately, and it still needs to consider the market rate.",
  L7, min=2)

# ---------------------------------------------------------------- PRP
C("prp_def", "prp", 1, "What does performance-related pay (PRP) attempt to do?",
  [idea("link individual rewards to performance", "link", "linked", "linking", "based on", "tied", "depend"),
   idea("performance", "performance", "perform")],
  "It attempts to link individual rewards to their (organisational) performance.", L7, next=["prp_assume"])
C("prp_assume", "prp", 2, "What is the fundamental assumption behind PRP?",
  [idea("financial rewards linked to performance", "financial", "money", "pay", "reward"),
   idea("act as a motivator", "motivate", "motivator", "motivation", "motivates")],
  "That financial rewards linked to performance act as a motivator to increase performance.", L7)
C("prp_types", "prp", 1, "PRP is based around two factors. Name them.",
  [idea("merit-based", "merit"), idea("goal-based", "goal", "goals", "objective", "objectives")],
  "Merit-based and goal-based.", L7, next=["prp_merit"])
C("prp_merit", "prp", 2, "What does merit-based PRP rely on?",
  [idea("a superior's judgement of performance", "superior", "manager", "boss", "supervisor", "judgement", "judgment", "judge")],
  "A superior's judgement of the subordinate's performance, usually yearly and linked to appraisal meetings, so it's subjective.", L7,
  next=["prp_goal"])
C("prp_goal", "prp", 2, "How does goal-based PRP work, and what's its weakness?",
  [idea("reward depends on meeting agreed or imposed objectives", "objectives", "goals", "targets", "meeting"),
   idea("not all jobs have clear goals the employee controls", "not all", "clear", "control", "controlled")],
  "Specific objectives are agreed (or imposed) and reward depends on meeting them; but not all jobs have clear goals, or goals the employee controls.",
  L7)
C("prp_subj", "prp", 2, "Which type of PRP tends to be much less subjective?",
  [["goal", "goal based"]], "Goal-based PRP.", L7,
  traps=[trap(["merit"], "Merit-based PRP relies on a superior's judgement, so it's the subjective one.", "prp", veto=True)])
C("prp_merit_id", "prp", 3, "Which type of PRP is this?",
  [["merit", "merit based"]], "Merit-based PRP.", L7,
  apply="At her annual appraisal, Zara's manager decides how big her pay rise should be from his view of how well she's done. Which kind of PRP?",
  traps=[trap(["goal"], "No goals were agreed; her pay depends on her superior's judgement, so it's merit-based.", "prp", veto=True)])
C("prp_pros", "prp", 2, "Give two argued benefits of PRP.",
  [idea("attract and retain good performers", "attract", "retain", "retention"), idea("improve motivation", "motivation", "motivate", "motivated"),
   idea("clarify job roles and duties", "clarify", "clear", "roles", "duties"), idea("identify developmental objectives", "developmental", "development"),
   idea("reward without needing to promote", "promote", "promotion")],
  "Attracting and retaining good performers, improving motivation, clarifying job roles and duties, identifying developmental objectives, and rewarding employees without the need to promote them.",
  L7, min=2)
C("prp_cons", "prp", 3, "Give two critiques of PRP.",
  [idea("reinforces hierarchy and management control", "hierarchy", "power", "control"),
   idea("lacks transparency (subjective)", "transparency", "transparent", "subjective"),
   idea("narrow focus on some parts of the work", "narrow", "focus"),
   idea("harms teamwork", "teamwork", "team", "teams"),
   idea("outside factors affect outcomes", "outside", "beyond", "external", "factors")],
  "It reinforces hierarchy and management control, often lacks transparency, encourages a narrow focus, can harm teamwork, and outcomes depend on factors outside employees' control.",
  L7, min=2)
C("prp_when", "prp", 3, "In what conditions is PRP favourable?",
  [idea("individual performance can be meaningfully measured", "measured", "measure", "measurable"),
   idea("the individual controls the outcome of their work", "control", "controls")],
  "Where individual performance can be meaningfully measured and individuals are in control of the outcome of their work.", L7)

# ================================================================ Lecture 8: emotional & aesthetic labour
C("el_def", "emotional", 1, "Define emotional labour.",
  [idea("managing feeling", "management of feeling", "managing feeling", "manage feelings", "managing emotions", "manage emotions", "control emotions", "feelings", "emotions"),
   idea("to create a publicly observable display", "display", "observable", "public", "publicly", "facial", "bodily", "show"),
   idea("sold for a wage", "wage", "paid", "pay", "exchange value", "sold")],
  "The management of feeling to create a publicly observable facial and bodily display; it is sold for a wage, so it has exchange value.",
  L8, min=2, next=["el_jobs"])
C("el_jobs", "emotional", 1, "Give two examples of jobs involving emotional labour from Lecture 8.",
  [idea("service roles", "service", "retail", "customer"), idea("police", "police"), idea("healthcare", "healthcare", "health", "nurse", "nurses", "doctor"),
   idea("lawyers", "lawyer", "lawyers")],
  "Service-based roles, the police, healthcare and lawyers.", L8, min=2)
C("el_high", "emotional", 2, "High emotional labour jobs have three factors. Give two.",
  [idea("frequent interaction with the public", "frequent", "public", "customers", "interactions"),
   idea("expected to induce emotions in others", "induce", "inducing", "emotions in others", "make others feel"),
   idea("employer controls these emotional interactions", "control", "management", "managed", "controlled")],
  "Frequent interactions with the public, the expectation of inducing emotions in others, and the management or control of these emotional interactions.",
  L8, min=2)
C("el_types", "emotional", 1, "What are the two types of emotional labour acting?",
  [idea("surface acting", "surface"), idea("deep acting", "deep")],
  "Surface acting and deep acting.", L8, next=["el_surface", "el_deep"])
C("el_surface", "emotional", 2, "What is surface acting?",
  [idea("changing outward expressions", "expression", "expressions", "outward", "surface", "face"),
   idea("faking or suppressing emotions", "fake", "faking", "suppress", "suppressing", "pretend", "hide", "hiding")],
  "Workers modify their expressions on the surface and suppress or fake emotions to comply with the emotion 'rules'.", L8,
  traps=[trap(["really feel", "actually feel", "genuinely feel", "experience the emotion"], "Actually feeling the required emotion is deep acting. Surface acting only changes outward expressions.", "acting", veto=True)])
C("el_deep", "emotional", 2, "What is deep acting?",
  [idea("trying to actually experience the required emotions", "feel", "feeling", "experience", "produce", "genuine", "genuinely", "really")],
  "Workers try to follow and experience the emotion 'rules', producing the desired feelings when interacting with others.", L8,
  traps=[trap(["fake", "faking", "pretend", "suppress"], "Faking or suppressing emotions is surface acting. Deep acting means trying to really feel them.", "acting", veto=True)])
C("el_surface_id", "emotional", 3, "Which type of acting is this?",
  [["surface", "surface acting"]], "Surface acting.", L8,
  apply="A call-centre worker is furious after a rude caller but keeps a bright, cheerful voice anyway. Which type of emotional labour acting?",
  traps=[trap(["deep"], "She isn't trying to feel cheerful, just sound it: that's surface acting.", "acting", veto=True)])
C("el_deep_id", "emotional", 3, "Which type of acting is this?",
  [["deep", "deep acting"]], "Deep acting.", L8,
  apply="Before each shift a nurse reminds herself how scared patients feel, so that she genuinely feels caring towards them. Which type of acting?",
  traps=[trap(["surface"], "She's working on her actual feelings, not just her face: that's deep acting.", "acting", veto=True)])
C("el_manage", "emotional", 2, "Give two ways employers manage emotional labour.",
  [idea("recruitment and training", "recruitment", "recruit", "training", "train", "hire", "hiring", "fit"),
   idea("monitoring and rewards", "monitor", "monitoring", "reward", "rewards"),
   idea("breaks, uniform and office space", "breaks", "uniform", "uniforms", "office", "space")],
  "Through recruitment and training (hiring people who 'fit'), monitoring and rewarding good EL, and things like breaks, uniform and office space.",
  L8, min=2)
C("el_why", "emotional", 2, "Why is emotional labour important? Give the two reasons.",
  [idea("high quality service and customer satisfaction", "service", "customer", "customers", "satisfaction"),
   idea("workplace wellbeing", "wellbeing", "well being", "welfare", "health")],
  "High quality service and customer satisfaction, and workplace wellbeing.", L8)
C("el_pos", "emotional", 2, "Give a positive experience of emotional labour.",
  [idea("congruence between feelings and display", "congruence", "match", "matches", "congruent"),
   idea("satisfaction from performing it", "satisfaction", "satisfying", "satisfied"),
   idea("work as a source of enjoyment", "enjoy", "enjoyment", "fun")],
  "Congruence between actual feelings and the emotions displayed, satisfaction from performing emotional labour (deep acting is linked to more life satisfaction), and work can be a source of enjoyment.",
  L8, min=1)
C("el_neg", "emotional", 2, "Give two negative experiences of emotional labour.",
  [idea("emotional exhaustion", "exhaustion", "exhausted", "burnout", "tired"),
   idea("dissatisfaction or alienation", "dissatisfaction", "alienation", "alienated"),
   idea("poor psychological health", "psychological", "mental health"),
   idea("fear, mistrust and defiance towards employers", "fear", "mistrust", "defiance"),
   idea("gap between faced and real feelings", "discrepancy", "discrepance", "real feelings", "gap"),
   idea("hard over long periods", "long periods", "long time")],
  "Emotional exhaustion, dissatisfaction, alienation and poor psychological health; close control can bring fear, mistrust and defiance; the gap between displayed and real feelings is hard to deal with; and it's challenging over long periods.",
  L8, min=2)
C("el_cont", "emotional", 3, "Is emotional labour only found in service jobs?",
  [idea("no: it varies along a continuum", "continuum", "varies", "vary", "most jobs", "all jobs", "every job", "not only", "no")],
  "No. It varies across a continuum; most jobs have emotional aspects because people interact with team members, supervisors and clients.", L8)

C("al_def", "aesthetic", 1, "What is aesthetic labour, in short?",
  [idea("workers' embodied capacities and attributes", "embodied", "appearance", "looks", "body", "attributes", "capacities"),
   idea("developed and commodified by employers", "commodify", "commodified", "commodity", "employers", "develop", "mobilise", "mobilize"),
   idea("to produce a style of service", "style", "service")],
  "A supply of embodied capacities and attributes that workers bring; employers mobilise, develop and commodify them (through recruitment, selection and training) into skills geared to producing a 'style' of service encounter.",
  L8, min=2, next=["al_parts"])
C("al_parts", "aesthetic", 1, "Aesthetic labour includes a worker's style and which two other things?",
  [idea("accent", "accent", "speech", "voice"), idea("attractiveness", "attractiveness", "attractive", "looks", "appearance")],
  "Their style, accent and attractiveness.", L8)
C("al_how", "aesthetic", 2, "Through which three processes do employers turn workers' attributes into 'skills'?",
  [idea("recruitment", "recruitment", "recruit", "recruiting"), idea("selection", "selection", "select", "selecting"), idea("training", "training", "train")],
  "Recruitment, selection and training.", L8, min=2)
C("al_prada", "aesthetic", 2, "Which company's managers in Japan were told to get rid of staff who didn't have its 'look'?",
  [["prada"]], "Prada.", L8, cloze="Managers at [Prada] in Japan were told to eliminate staff without the brand's look.")
C("al_lookism", "aesthetic", 1, "What is lookism?",
  [idea("employment discrimination", "discrimination", "discriminate", "discriminating"),
   idea("based on appearance", "appearance", "looks", "attractiveness", "how they look")],
  "Employment discrimination centred on employee appearance.", L8, next=["al_law"])
C("al_law", "aesthetic", 2, "Which UK law aims to stop appearance-based discrimination like this?",
  [["equality act", "equality"]], "The Equality Act 2010.", L8, cloze="The [Equality] Act 2010 aims to stop this.")
C("al_advocates", "aesthetic", 3, "How do advocates of aesthetic labour defend it?",
  [idea("there's a business case", "business case", "business", "brand"),
   idea("standards apply evenly to all workers", "evenly", "equally", "all workers", "everyone", "same")],
  "It's not discrimination if there's a business case, and standards are applied evenly to all workers.", L8, min=1, next=["al_critics"])
C("al_critics", "aesthetic", 3, "What do critics of aesthetic labour argue?",
  [idea("preferred dispositions aren't equally distributed in society", "not equally", "unequal", "unequally", "distributed", "socially"),
   idea("the 'right' look is usually middle class", "middle class", "class", "conventional")],
  "The preferred dispositions aren't equally socially distributed, and the 'right' aesthetic is often middle class and conventional.", L8, min=1)
C("al_hybrid", "aesthetic", 3, "Shop assistants are low paid, so how do retailers get a middle-class aesthetic? Give one way.",
  [idea("products appeal to staff as consumers", "consumer", "consumers", "products", "brand"),
   idea("hire 'hybrid' worker-consumers", "hybrid", "buy")],
  "The products resonate with employees' consumer interests (not their interests as workers), and they hire hybrid worker-consumers who will buy the brand.",
  L8, min=1, next=["al_turnover"])
C("al_turnover", "aesthetic", 3, "Why do these hybrid worker-consumers often lead to high turnover?",
  [idea("their satisfaction is short-lived", "short lived", "short", "doesn t last", "doesnt last", "fades", "wears off", "temporary")],
  "Their satisfaction is often short-lived, so turnover is high.", L8)
C("al_retail", "aesthetic", 2, "In retail, why does aesthetic labour matter to customers?",
  [idea("consumers choose where to shop by image and design", "image", "images", "design", "where to shop")],
  "Consumers decide where to shop based on 'images' and design, and they buy into these social distinctions.", L8)

# ================================================================ Lecture 10: international HRM
C("gl_def", "global", 1, "Define globalisation.",
  [idea("international economic integration", "integration", "integrated", "economic", "connected"),
   idea("buying and selling across the world", "world", "global", "across borders", "international", "worldwide")],
  "A process of international economic integration: a shift from national and regional markets to a global system where people and organisations can buy and sell goods and services across the world easily.",
  L10, min=1, next=["gl_causes"])
C("gl_causes", "global", 1, "What are the two causes of globalisation in Lecture 10?",
  [idea("technology", "technology", "technological", "tech"), idea("government action", "government", "governments", "policy", "policies")],
  "Technology and government action.", L10, next=["gl_tech", "gl_gov"])
C("gl_tech", "global", 2, "What are the two main technology drivers of globalisation?",
  [idea("transportation", "transport", "transportation"), idea("ICTs", "ict", "icts", "communication", "information", "internet")],
  "Transportation, and information and communication technologies (ICTs).", L10)
C("gl_gov", "global", 2, "Give two government actions that drove globalisation.",
  [idea("liberalising trade", "liberalisation", "liberalise", "liberalization", "free trade", "liberal"),
   idea("removing exchange controls and tariffs", "tariff", "tariffs", "exchange controls", "barriers"),
   idea("international standardisation", "standardisation", "standardization", "standards", "standardise"),
   idea("policies promoting integration", "integration", "promoting")],
  "Liberalisation of global trade, reducing or removing foreign exchange controls and tariff barriers, more international standardisation, and policies promoting free trade and integration.",
  L10, min=2)
C("gl_ihrm", "global", 1, "Define international HRM (IHRM).",
  [idea("how multinational companies manage people", "multinational", "multinationals", "mnc", "mncs", "companies"),
   idea("across international boundaries", "international", "boundaries", "borders", "countries", "worldwide")],
  "The process by which multinational companies (MNCs) manage people across international boundaries.", L10, next=["gl_expat"])
C("gl_expat", "global", 2, "Is IHRM just about managing expatriates?",
  [idea("no: it's the worldwide management of all people", "worldwide", "all", "everyone", "not just", "not only", "no")],
  "No. It involves the worldwide management of people, not just of expatriates.", L10)
C("gl_complex", "global", 2, "Give two complexities of IHRM.",
  [idea("different cultures and institutions across borders", "culture", "cultures", "institutions", "boundaries", "borders"),
   idea("a diverse workforce", "diverse", "diversity"),
   idea("how far to align subsidiaries with the parent", "align", "subsidiary", "subsidiaries", "parent"),
   idea("centralised vs decentralised decisions", "centralised", "decentralised", "centralized", "decentralized"),
   idea("managing expatriates", "expatriate", "expatriates", "repatriation", "expat"),
   idea("broader HR expertise needed", "expertise", "broader")],
  "Different cultures and institutions across borders, a diverse workforce, how far to align subsidiaries' HR with the parent company, balancing centralised and decentralised decisions, managing expatriates (selection, training, pay, adjustment, repatriation), and needing broader expertise.",
  L10, min=2)

C("st_three", "staffing", 1, "Name the three approaches to structuring international organisations.",
  [["ethnocentric", "ethno"], ["polycentric", "poly"], ["geocentric", "geo"]],
  "Ethnocentric, polycentric and geocentric.", L10, min=3, next=["st_ethno", "st_poly", "st_geo"])
C("st_ethno", "staffing", 1, "Which approach uses the same HRM practices in foreign subsidiaries as in the home country?",
  [["ethnocentric"]], "The ethnocentric approach.", L10,
  traps=[trap(["polycentric"], "Polycentric follows local practice. Exporting home-country practices is ethnocentric.", "centric", veto=True),
         trap(["geocentric"], "Geocentric hires the best person from anywhere. Home-country practices abroad is ethnocentric.", "centric", veto=True)],
  next=["st_ethno_why"])
C("st_ethno_why", "staffing", 2, "Why might a firm take the ethnocentric approach?",
  [idea("the people sent understand the company's ethos, products and technology", "ethos", "products", "technology", "understand", "understanding"),
   idea("there's a shortage of skilled local staff", "shortage", "lack", "skilled", "experienced")],
  "The people appointed fully understand the company ethos, products and technology, which may be essential where there's a shortage of skilled, experienced local personnel.",
  L10, min=1)
C("st_poly", "staffing", 1, "Which approach follows the practices of the country the firm is locating in and employs locals?",
  [["polycentric"]], "The polycentric approach.", L10,
  traps=[trap(["ethnocentric"], "Ethnocentric uses home-country practices. Following local practice with local staff is polycentric.", "centric", veto=True),
         trap(["geocentric"], "Geocentric hires from anywhere. Following local practice with local staff is polycentric.", "centric", veto=True)],
  next=["st_poly_adv"])
C("st_poly_adv", "staffing", 2, "Give an advantage of polycentric staffing.",
  [idea("locals know the culture, language and ways of business", "culture", "language", "familiar", "local knowledge", "ways of doing business"),
   idea("they already have useful contacts", "contacts", "network", "connections")],
  "Local staff are familiar with the culture, language and ways of doing business, and probably already have useful contacts.", L10, min=1, next=["st_poly_risk"])
C("st_poly_risk", "staffing", 3, "What's the risk if polycentric staffing becomes widespread?",
  [idea("HQ's social understanding and cultural awareness of the subsidiaries weakens", "hq", "headquarters", "head office", "less effective", "awareness", "understanding")],
  "HQ's social understanding and cultural awareness become increasingly less effective in relation to the subsidiaries.", L10)
C("st_mix", "staffing", 3, "Which countries' companies tend to 'mix and match', taking the best from each culture?",
  [idea("British", "british", "uk", "britain"), idea("Japanese", "japanese", "japan")],
  "British and Japanese companies.", L10)
C("st_geo", "staffing", 1, "Which approach hires the appropriate person from anywhere in the group or outside it?",
  [["geocentric"]], "The geocentric approach.", L10,
  traps=[trap(["polycentric"], "Polycentric employs locals. Hiring the right person from anywhere is geocentric.", "centric", veto=True),
         trap(["ethnocentric"], "Ethnocentric sends home-country practices out. Hiring from anywhere is geocentric.", "centric", veto=True)],
  next=["st_geo_when"])
C("st_geo_when", "staffing", 2, "When does the geocentric approach usually work?",
  [idea("in a mature, large business", "mature", "large", "big"), idea("with great international experience", "experience", "international")],
  "Usually only in a mature, large business with great international experience.", L10, min=1, next=["st_geo_ex"])
C("st_geo_ex", "staffing", 3, "In which industry is the geocentric approach common, according to Lecture 10?",
  [["hospitality", "hotel", "hotels"]], "The international hospitality industry (hotel managers from neither the HQ country nor the host country).", L10)
C("st_id_ethno", "staffing", 3, "Which approach is this?",
  [["ethnocentric"]], "Ethnocentric.", L10,
  apply="A US firm opens a factory in Vietnam and sends American managers to run it with exactly the same HR policies as at home. Which approach?",
  traps=[trap(["polycentric", "geocentric"], "Home-country managers and home-country policies abroad is the ethnocentric approach.", "centric", veto=True)])
C("st_id_poly", "staffing", 3, "Which approach is this?",
  [["polycentric"]], "Polycentric.", L10,
  apply="A Scottish company opening in Brazil hires Brazilian managers and follows Brazilian HR practices. Which approach?",
  traps=[trap(["ethnocentric", "geocentric"], "Local managers and local practices is the polycentric approach.", "centric", veto=True)])
C("st_id_geo", "staffing", 3, "Which approach is this?",
  [["geocentric"]], "Geocentric.", L10,
  apply="A hotel group headquartered in France runs its Dubai hotel with an Irish general manager chosen as the best person in the group. Which approach?",
  traps=[trap(["ethnocentric", "polycentric"], "The manager is from neither the HQ country nor the host country: the best person from anywhere is geocentric.", "centric", veto=True)])

C("in_four", "intl", 1, "Give two HR limitations in international organisations from Lecture 10.",
  [idea("ethics and CSR", "ethics", "ethical", "csr", "social responsibility"), idea("pay and benefits", "pay", "benefits"),
   idea("trade unions", "union", "unions"), idea("training and development", "training", "development")],
  "Ethics and corporate social responsibility, pay and benefits, trade unions, and training and development.", L10, min=2)
C("in_ethics", "intl", 2, "Why is ethics a challenge for international HR?",
  [idea("ethical standards vary across countries and cultures", "vary", "varies", "different", "differ", "countries", "cultures")],
  "Ethical standards vary across countries and cultures: practices seen as unethical in the UK may be accepted or expected elsewhere.", L10, next=["in_ethics_ex"])
C("in_ethics_ex", "intl", 2, "Give two practices that are accepted in some countries but seen as unethical in the UK.",
  [idea("bribery and gift-giving", "bribery", "bribe", "bribes", "gift", "gifts"), idea("hiring family connections", "family", "familial", "relatives", "nepotism"),
   idea("favouring groups in recruitment", "favouring", "favoring", "favour", "favor"), idea("child labour", "child", "children"),
   idea("gender inequality in pay and opportunities", "gender", "women")],
  "Bribery and gift-giving, hiring familial connections, favouring certain groups in recruitment, child labour, and gender inequality in pay and opportunities.",
  L10, min=2)
C("in_pay", "intl", 2, "Why is setting expatriate pay complex?",
  [idea("must be attractive enough to take the overseas post", "attract", "competitive", "persuade", "sway", "encourage", "take overseas"),
   idea("without discouraging their return", "return", "come back", "coming back", "repatriation")],
  "It has to be competitive enough to persuade people to take overseas posts without discouraging them from coming back.", L10, next=["in_equal"])
C("in_equal", "intl", 3, "Why is global equal pay unrealistic?",
  [idea("living standards and labour markets vary between countries", "living standards", "cost of living", "labour markets", "labor markets", "vary", "differ", "different")],
  "Local living standards and labour markets vary, so global equal pay is unrealistic.", L10)
C("in_unions", "intl", 2, "Give an example from Lecture 10 of how trade union influence varies by country.",
  [idea("strong in Germany", "germany", "german"), idea("weaker in the USA", "usa", "us", "america", "american")],
  "Unions are strong in Germany and weaker in the USA.", L10, min=1)
C("in_union_hr", "intl", 3, "Give two ways trade unions complicate international HR.",
  [idea("they affect pay, benefits and conditions", "pay", "benefits", "conditions"),
   idea("collective bargaining under different labour laws", "collective bargaining", "bargaining", "labour laws", "labor laws", "laws"),
   idea("balancing global policies with local union agreements", "local", "global", "balance", "balancing", "agreements")],
  "They affect HR policies on pay, benefits and conditions; collective bargaining is harder across different labour laws; and global policies must be balanced with local union agreements.",
  L10, min=2)
C("in_training", "intl", 2, "Give two challenges for training and development across countries.",
  [idea("varied skills, learning preferences and expectations", "skills", "learning preferences", "expectations", "varied"),
   idea("must be culturally appropriate", "culturally", "cultural", "local norms", "appropriate"),
   idea("multiple languages and interpreters add time and cost", "language", "languages", "interpreter", "interpreters", "cost"),
   idea("standardisation vs localisation", "standardisation", "standardization", "localisation", "localization", "customised", "customized"),
   idea("trainers must travel", "travel", "trainers")],
  "Staff have varied skills, learning preferences and expectations; training must be culturally appropriate; several languages may need interpreters, adding time and cost; firms must decide what is standardised vs localised; and trainers must travel.",
  L10, min=2)
C("in_div", "intl", 1, "Global diversity in HRM practice comes from two kinds of variation. Name them.",
  [idea("institutional", "institutional", "institution", "institutions"), idea("cultural", "cultural", "culture")],
  "Institutional variations and cultural variations.", L10, next=["in_inst", "in_cult"])
C("in_inst", "intl", 2, "Give an example of an institutional variation HR must deal with.",
  [idea("labour laws, tax and employment regulation", "law", "laws", "tax", "taxation", "regulation", "regulations", "legal"),
   idea("wage levels, labour markets and cost of living", "wage", "wages", "labour market", "cost of living")],
  "Local labour laws, taxation and employment regulations, and local wage levels, labour markets and cost of living.", L10, min=1)
C("in_cult", "intl", 2, "What do cultural variations affect, according to Lecture 10?",
  [idea("management styles", "management style", "management styles", "managing"), idea("motivation", "motivation", "motivate"),
   idea("communication", "communication", "communicate"), idea("employee expectations", "expectations", "expect")],
  "Values, norms and beliefs affect management styles, motivation, communication and employee expectations.", L10, min=2, next=["in_cult_adapt"])
C("in_cult_adapt", "intl", 3, "How should HR strategy respond to cultural variation?",
  [idea("adapt to the local cultural context", "adapt", "adapted", "local", "localise", "tailor"),
   idea("while staying aligned with global goals", "global", "aligned", "alignment", "organisation's goals")],
  "Adapt HR strategies to local cultural contexts while keeping them aligned with the organisation's global goals.", L10)
C("in_type_id", "intl", 3, "Which kind of variation is this?",
  [["institutional"]], "An institutional variation.", L10,
  apply="A firm's Paris office must follow French limits on working hours and pay French employment taxes. Is that an institutional or a cultural variation?",
  traps=[trap(["cultural"], "Laws, taxes and regulation are institutional. Values, norms and beliefs are cultural.", "variation", veto=True)])

# ================================================================ villagers asking for HR advice (trade questions)
ANY = ["trade:any"]
C("tr_smart", "smart", 1, "Help them turn it into a better objective: which two SMART words is it missing most?",
  [["measurable", "measureable", "specific"], ["timely", "time bound", "deadline", "attainable", "relevant"]],
  "It isn't Measurable (how much?) or Timely (by when?); a SMART target would say how much, and by when.", L5, min=1,
  npc="My boss says my target this year is 'farm better'. That's not much of a target, is it?", on=["trade:farmer"] + ANY)
C("tr_keeper", "appraisal", 2, "Explain what this kind of review is checking.",
  [idea("would they fight to keep you if you left", "fight", "keep", "left", "leave", "keeper")],
  "That's like Netflix's Keeper Test: if you left tomorrow, would they fight to keep you? If not, they'd part ways.", L5,
  npc="My guild master asked: 'If Bram quit tomorrow, would we fight to keep him?' What on earth is that about?", on=ANY)
C("tr_360", "appraisal", 1, "Tell them what this kind of appraisal is called.",
  [["360", "multi rater", "multi source", "multisource"]],
  "It's 360-degree feedback: data from a variety of sources, not just your line manager.", L5,
  npc="This year everyone I work with, my boss, my apprentices and even customers, is rating me. What's that called?", on=ANY)
C("tr_pm_dev", "pm", 1, "Tell the villager which purpose of performance management this is.",
  [["development", "developmental"]], "That's the development purpose: needs, training and an action plan.", L5,
  npc="My review was all about what I need to learn and which training to go on. No talk of pay at all! What's that for?", on=ANY,
  traps=[trap(["management", "managerial"], "No pay or promotion decisions were made: needs and training are the development purpose.", "purposes", veto=True)])
C("tr_forced", "methods", 2, "Name the appraisal method they're describing.",
  [["forced distribution", "forced ranking", "forced"]], "That's the forced distribution method (a comparative approach).", L5,
  npc="My boss says exactly 10% of us must be rated 'poor' this year, however well we all do. What is this method?", on=["trade:librarian"] + ANY)
C("tr_prp", "prp", 2, "Which kind of PRP is this, and what's a known downside?",
  [idea("merit-based", "merit"), idea("it's subjective / lacks transparency", "subjective", "transparency", "transparent", "judgement", "judgment", "unfair")],
  "That's merit-based PRP: it relies on your superior's judgement, so it's subjective and can lack transparency.", L7,
  npc="My pay rise depends on whether the master smith thinks I've done well. It feels like a coin toss!", on=["trade:armorer", "trade:weaponsmith", "trade:toolsmith"] + ANY)
C("tr_market", "pay", 1, "Tell them which way of setting base pay this is.",
  [["market", "market rate", "market rates"]], "That's market rate analysis: pay based on what similar jobs get in the industry.", L7,
  npc="We set wages by checking what other villages pay their fishermen. Is there a name for that?", on=["trade:fisherman"] + ANY)
C("tr_el", "emotional", 2, "Explain what they're doing, using the course term.",
  [idea("surface acting", "surface"), idea("it's emotional labour", "emotional labour", "emotional labor", "emotional")],
  "That's emotional labour, and faking the smile is surface acting.", L8, min=1,
  npc="I smile at every trader, even when I'm in a terrible mood. I'm basically faking it all day. Is that normal?", on=["trade:cleric"] + ANY,
  traps=[trap(["deep"], "Faking a smile without feeling it is surface acting; deep acting is trying to really feel it.", "acting", veto=True)])
C("tr_look", "aesthetic", 2, "Name the issue and the law that covers it.",
  [idea("lookism", "lookism", "appearance", "aesthetic labour"), idea("Equality Act 2010", "equality act", "equality")],
  "That's lookism, discrimination based on appearance (aesthetic labour); the Equality Act 2010 aims to stop it.", L8, min=1,
  npc="The new shop only hires villagers who 'look the part'. My cousin was turned down for his face. Is that allowed?", on=["trade:shepherd", "trade:leatherworker"] + ANY)
C("tr_poly", "staffing", 2, "Which staffing approach would that be?",
  [["polycentric"]], "That's the polycentric approach: follow local practice and employ locals.", L10,
  npc="We're opening a branch in the desert village. Should we just hire desert villagers who know the area and do things their way?", on=["trade:cartographer"] + ANY,
  traps=[trap(["ethnocentric", "geocentric"], "Hiring locals and following local ways is polycentric.", "centric", veto=True)])
C("tr_expat_pay", "intl", 2, "Explain what the pay offer has to balance.",
  [idea("attractive enough to go", "attract", "competitive", "persuade", "tempt", "worth", "take"),
   idea("without discouraging return", "return", "come back", "coming back", "stay")],
  "It must be competitive enough to persuade them to take the post, without discouraging them from coming back.", L10,
  npc="We want to send our best mason to the snowy village for two years. How do we set his pay?", on=["trade:mason"] + ANY)
C("tr_reward", "reward", 1, "Give the three things reward systems are for.",
  [idea("attract", "attract", "recruit"), idea("retain", "retain", "keep"), idea("motivate", "motivate", "motivation")],
  "Reward systems exist to attract, retain and motivate staff.", L7, min=3,
  npc="Why should I give my workers free bread over winter? What's the point of rewards anyway?", on=["trade:butcher", "trade:farmer"] + ANY)


def build(out):
    ids = collections.Counter(c["id"] for c in CH)
    dups = [i for i, n in ids.items() if n > 1]
    assert not dups, dups
    for c in CH:
        assert c["topic"] in TOPICS, c["id"]
        for n in c.get("next", []): assert n in ids, (c["id"], n)
    data = {"topics": TOPICS, "terms": TERMS, "challenges": CH}
    with open(out, "w") as f: f.write(json.dumps(data, ensure_ascii=False, indent=1) + "\n")
    print(len(CH), "challenges,", len(TERMS), "terms,", len(TOPICS), "topics")
    print(collections.Counter(c["topic"] for c in CH))


if __name__ == "__main__":
    build(sys.argv[1])
