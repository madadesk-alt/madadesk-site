POST = dict(
  slug="ai-architect-small-business",
  fr_slug="architecte-ia-pme",
  date="2026-12-21",
  title="AI architect: design your AI setup before you buy tools",
  seo_title="AI architect for small businesses: design your AI setup before buying tools | MADADESK",
  desc="What an AI architect does, why the simplest solution is often the right one, the difference between a workflow and an agent, and how to stay in control of an AI setup in a small business.",
  intro="Many businesses start with AI by buying a subscription: an assistant here, an automation tool there, a chatbot on the website. After a few months, it gets hard to tell what's running, with which data, and who checks the result. An AI architect works the other way round: they start from what you want to achieve, then pick the tools.",
  service=("/en/#formules", "See our plans and pricing"),
  body="""
<h2>What an AI architect does</h2>
<p>Before anything gets installed, they decide how your AI setup will work: which tasks to give to AI, with which tools, how those tools connect to your inbox, your CRM or your online store, and at what point a person approves. You get a written plan that you can read and discuss before spending anything on subscriptions.</p>

<h2>Simplest first</h2>
<p>Anthropic, the company that makes Claude, has published a guide on building agent-based systems. Its starting advice: look for the simplest solution possible, and only add complexity when it clearly improves the result. The guide also notes that for many uses, a single call to a model, well prepared and given the right information, is enough.</p>
<p>So a need pitched as an "AI agent" can often be handled by a fixed sequence: an email comes in, AI sorts it and drafts a reply, a person checks and sends it. It's less exciting to talk about, but it's more predictable and cheaper.</p>

<h2>Workflow or agent: the difference that matters</h2>
<p>The same guide separates two families. In a workflow, the steps are written in advance and AI steps in at set points. In an agent, the model decides for itself which steps to take and which tools to use.</p>
<p>An agent is more flexible, but it takes longer, costs more, and its mistakes can compound. The guide recommends testing it extensively in an isolated environment, with guardrails, before giving it real work.</p>
<p>For a small business, the useful question is simple: does the task always follow the same path? If it does, a workflow will do. If each case needs searching, comparing and deciding, an agent can be worth it, as long as it's properly supervised.</p>

<h2>Questions to answer before choosing a tool</h2>
<ul>
<li>Which tasks take up your time every week, and which of them follow stable rules?</li>
<li>Where is the data they need: inbox, CRM, spreadsheet, online store?</li>
<li>What must never go out without a person approving it?</li>
<li>When AI gets something wrong, who notices, and who fixes it?</li>
<li>What monthly budget are you willing to spend, subscriptions included?</li>
</ul>

<h2>Staying in control</h2>
<p>Anthropic's guide includes checkpoints where the agent waits for human feedback, and limits such as a maximum number of steps. At MADADESK, we apply the same principle: AI prepares, and a person checks before anything goes out to a customer.</p>
<p>The guide also warns about frameworks that stack layers on top of each other. They speed up the start, but they hide what's really happening and make errors harder to track down. A good plan states clearly which tools are used and why, so you know what you're paying for and what's running in your name.</p>

<h2>How we work at MADADESK</h2>
<p>We start with your tasks. After the free audit, we give you a written plan: the tasks we picked, the tools chosen, the connections to your software and the steps a person approves. If the plan suits you, we set it up, test it on your real cases, then monitor and adjust it.</p>
""",
  faq=[
    ("Does a small business need an AI architect?",
     "Not always. For a single simple task, a well-configured tool is enough. As soon as several tools have to work together or touch your customer data, a plan avoids duplicates and unnecessary subscriptions."),
    ("What's the difference between a workflow and an AI agent?",
     "In a workflow, the steps are set in advance and AI steps in at specific points. In an agent, the model chooses its own steps and tools. An agent is more flexible, but slower, more expensive and harder to control."),
    ("Can an AI agent work unsupervised?",
     "Technically yes, but serious guidance calls for human checkpoints and thorough testing before giving it autonomy. At MADADESK, nothing goes out to a customer without being checked."),
  ],
)
