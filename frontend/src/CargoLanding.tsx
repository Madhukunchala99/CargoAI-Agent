import React, { useEffect, useRef, useState } from 'react'
import {
  Anchor, ArrowDown, ArrowRight, Boxes, ChevronRight, CircleHelp,
  Compass, Database, GitBranch, Menu, ShieldCheck, Ship, Wallet, X, Activity,
  BarChart3, ClipboardList, Plane, TrainFront, Truck, Play, Pause, Maximize2, Rotate3D, ChevronDown, Network, MousePointer2
} from 'lucide-react'
import heroShip from './assets/landing/ship.webp'
import port from './assets/landing/port.webp'
import warehouse from './assets/landing/warehouse.webp'
import air from './assets/landing/air.webp'
import controlRoom from './assets/landing/control-room.webp'
import rail from './assets/landing/rail.webp'
import road from './assets/landing/road.webp'
import dashboardOverview from './assets/landing/dashboard-0.webp'
import dashboardAnalytics from './assets/landing/dashboard-1.webp'
import dashboardRecords from './assets/landing/dashboard-2.webp'
import liveScene from './assets/cargo-login-hero-live.html?url'
import './cargo-landing.css'
import './cargo-landing-expanded.css'

const WORKSPACE = '/workspace'

const capabilities = [
  {
    title: 'Shipment & risk intelligence',
    description: 'Investigate delays, trace supporting shipment records and identify risks that need attention.',
    image: port, alt: 'Commercial container terminal with cranes and cargo trucks', icon: Ship,
  },
  {
    title: 'Inventory & sourcing',
    description: 'Understand stock cover, evaluate alternative sources and assess the impact on customer orders.',
    image: warehouse, alt: 'Logistics warehouse with inventory racks and a worker', icon: Boxes,
  },
  {
    title: 'Mitigation & cost planning',
    description: 'Compare recovery options, check relevant policies and evaluate estimated costs against available budgets.',
    image: air, alt: 'Cargo aircraft being loaded on an airport apron', icon: Wallet,
  },
]

const tours = [
  { title: 'Control tower', icon: Activity, image: dashboardOverview, alt: 'Original Cargo AI control tower with risk composition and shipment KPIs', heading: 'Know where attention is needed.', detail: 'Review historical risk exposure and shipment status in a centralized operations dashboard.', points: ['Risk composition and priority shipments', 'Delayed shipments and stock-cover indicators'] },
  { title: 'Analytics', icon: BarChart3, image: dashboardAnalytics, alt: 'Original Cargo AI dashboard with delay trends, risk by hub and carrier delay charts', heading: 'Understand operational patterns.', detail: 'Compare delay trends, risk by hub and carrier performance, using the supplied operational dataset.', points: ['Arrival-month delay trends', 'Hub and carrier-level risk analysis'] },
  { title: 'Shipment records', icon: ClipboardList, image: dashboardRecords, alt: 'Original Cargo AI shipment record table with filters and investigation links', heading: 'Go from overview to evidence.', detail: 'Filter shipment records by hub, carrier, status and risk, then start a focused investigation.', points: ['Search and filter shipment records', 'Open a shipment investigation'] },
]

const freightModes = [
  {title: 'Sea', icon: Ship, image: heroShip, alt: 'Container ship on the ocean near a port', heading: 'Sea freight', text: 'Understand ocean shipment delays and their possible downstream impact.'},
  {title: 'Road', icon: Truck, image: road, alt: 'Freight trucks on a coastal highway at sunset', heading: 'Road freight', text: 'Explore the connections between transport records, destination hubs and customer commitments.'},
  {title: 'Rail', icon: TrainFront, image: rail, alt: 'Container freight train at an intermodal terminal', heading: 'Rail freight', text: 'Illustrates the intermodal connections in a global supply chain.'},
  {title: 'Air', icon: Plane, image: air, alt: 'Cargo aircraft being loaded at an airport', heading: 'Air freight', text: 'Compare time-sensitive freight options where supported by the available data and policy.'},
]

const questions = [
  {question:'What can I ask Cargo AI?', answer:'Ask about shipment delays, risk prioritization, inventory coverage, sourcing alternatives and budget-aware mitigation options. The agent investigates using available business records, policies and deterministic calculations.'},
  {question:'Does Cargo AI track shipments in real time?', answer:'This academic prototype uses synthetic historical data. The freight images and interactive 3D scene are visual illustrations, not real-time tracking. Live enterprise integrations would be a future enhancement.'},
  {question:'Can the AI execute a mitigation action?', answer:'No. Cargo AI recommends options based on evidence. An eligible recommendation explicitly submitted for review can be approved or rejected by an authorized manager. Operational actions are simulated.'},
  {question:'How do I access the workspace?', answer:'Select Get started and sign in using an invited account. The existing Firebase authentication and role-based permissions determine access.'},
]

const steps = [
  { icon: CircleHelp, title: 'Ask a question', text: 'Investigate a shipment or describe an operational problem in plain English.' },
  { icon: Database, title: 'Collect evidence', text: 'Retrieve business records and relevant company policies from connected data sources.' },
  { icon: GitBranch, title: 'Evaluate the options', text: 'Hybrid agentic workflows and Python tools assess risk, inventory, costs and feasibility.' },
  { icon: ShieldCheck, title: 'Keep humans in control', text: 'Eligible recommendations can be submitted for authorized human review. Actions are simulated.' },
]

function Brand() {
  return <a className="clp-brand" href="/" aria-label="Cargo AI homepage">
    <span className="clp-brand-mark"><Anchor aria-hidden="true" size={24} strokeWidth={2.1}/></span>
    <span>Cargo<span className="clp-brand-ai"> AI</span></span>
  </a>
}

export default function CargoLanding() {
  const [menuOpen, setMenuOpen] = useState(false)
  const [tour, setTour] = useState(0)
  const [mode, setMode] = useState(0)
  const [playing, setPlaying] = useState(false)
  const [sceneOpen, setSceneOpen] = useState(false)
  const lightbox = useRef<HTMLDialogElement>(null)
  const currentTour = tours[tour]
  const currentMode = freightModes[mode]

  useEffect(() => {
    if (!playing) return
    const timer = window.setInterval(() => setMode(m => (m + 1) % freightModes.length), 4800)
    return () => window.clearInterval(timer)
  }, [playing])

  function selectTab(event: React.KeyboardEvent<HTMLDivElement>) {
    const keys = ['ArrowRight','ArrowLeft','Home','End']
    if (!keys.includes(event.key)) return
    event.preventDefault()
    const next = event.key === 'Home' ? 0 : event.key === 'End' ? tours.length-1 :
      (tour + (event.key === 'ArrowRight' ? 1 : -1) + tours.length) % tours.length
    setTour(next)
    event.currentTarget.querySelectorAll<HTMLButtonElement>('[role="tab"]')[next]?.focus()
  }
  const links = [
    { label: 'Capabilities', href: '#capabilities' },
    { label: 'Product tour', href: '#product-tour' },
    { label: 'How it works', href: '#workflow' },
    { label: 'Live logistics', href: '#live-logistics' },
  ]
  return <div className="cargo-landing">
    <a className="clp-skip" href="#landing-content">Skip to content</a>
    <header className="clp-header">
      <div className="clp-wrap clp-nav">
        <Brand/>
        <nav aria-label="Product navigation" className="clp-desktop-nav">
          {links.map(link => <a key={link.href} href={link.href}>{link.label}</a>)}
        </nav>
        <div className="clp-nav-actions">
          <a className="clp-signin" href={WORKSPACE}>Sign in</a>
          <a className="clp-button clp-button-gold clp-header-cta" href={WORKSPACE}>Get started <ArrowRight size={17}/></a>
          <button className="clp-menu" type="button" onClick={() => setMenuOpen(v => !v)}
            aria-expanded={menuOpen} aria-controls="clp-mobile-navigation" aria-label={menuOpen ? 'Close navigation' : 'Open navigation'}>
            {menuOpen ? <X size={24}/> : <Menu size={24}/>}
          </button>
        </div>
      </div>
      {menuOpen && <nav id="clp-mobile-navigation" className="clp-mobile-nav" aria-label="Mobile navigation">
        {links.map(link => <a key={link.href} href={link.href} onClick={() => setMenuOpen(false)}>{link.label}<ChevronRight size={16}/></a>)}
        <a href={WORKSPACE}>Sign in <ArrowRight size={16}/></a>
      </nav>}
    </header>
    <main id="landing-content">
      <section className="clp-hero" aria-labelledby="clp-title">
        <img className="clp-hero-photo" src={heroShip} alt="Container ship approaching an illuminated commercial port at dusk" fetchPriority="high"/>
        <div className="clp-hero-shade"/>
        <div className="clp-wrap clp-hero-inner">
          <div className="clp-hero-copy">
            <div className="clp-product-tag"><span/> Supply chain decision intelligence</div>
            <h1 id="clp-title">From disruption<br/>to <span>decision.</span></h1>
            <p>Transform fragmented logistics information into evidence-backed insights. Investigate shipment risks, compare recovery options and make informed decisions with Cargo AI.</p>
            <div className="clp-actions">
              <a className="clp-button clp-button-gold clp-big-button" href={WORKSPACE}>Get started <ArrowRight size={20}/></a>
              <a className="clp-button clp-button-ghost clp-big-button" href="#capabilities">Explore the platform <ArrowDown size={17}/></a>
            </div>
            <p className="clp-invite"><ShieldCheck size={17}/> Secure, invitation-only workspace</p>
          </div>
        </div>
        <div className="clp-hero-bottom">
          <div className="clp-wrap clp-pillars">
            <span><Compass size={20}/> Operational intelligence</span>
            <span><Database size={20}/> Evidence-backed analysis</span>
            <span><ShieldCheck size={20}/> Human-controlled decisions</span>
          </div>
        </div>
      </section>
      <section id="capabilities" className="clp-section clp-wrap">
        <div className="clp-section-heading">
          <div><h2>See the risk.<br/><span>Understand what matters.</span></h2></div>
          <p>One intelligent workspace for investigating disruptions, understanding business impact and evaluating response options.</p>
        </div>
        <div className="clp-cap-grid">
          {capabilities.map(({ title, description, image, alt, icon: Icon }) =>
            <article key={title} className="clp-cap-card">
              <div className="clp-card-image"><img src={image} alt={alt} loading="lazy"/><span className="clp-card-icon"><Icon size={25}/></span></div>
              <div className="clp-card-content"><h3>{title}</h3><p>{description}</p></div>
            </article>
          )}
        </div>
      </section>
      <section id="product-tour" className="clp-product-section">
        <div className="clp-wrap clp-section">
          <div className="clp-section-heading">
            <h2>See the real <span>Cargo AI workspace.</span></h2>
            <p>Explore the actual application screens, from the operations control tower to individual shipment records.</p>
          </div>
          <div className="clp-tour">
            <div className="clp-tour-tabs" role="tablist" aria-label="Workspace screenshots" onKeyDown={selectTab}>
              {tours.map(({title, icon:Icon},i) => <button key={title} id={'clp-tab-'+i} type="button" role="tab" aria-selected={tour===i} aria-controls="clp-tour-panel" tabIndex={tour===i?0:-1} onClick={()=>setTour(i)}><Icon size={19}/><span>{title}</span></button>)}
            </div>
            <div id="clp-tour-panel" role="tabpanel" aria-labelledby={'clp-tab-'+tour} className="clp-tour-panel">
              <div className="clp-screen">
                <div className="clp-screen-top"><span className="clp-screen-brand"><Anchor size={17}/> Cargo AI</span><button type="button" className="clp-screen-expand" onClick={()=>lightbox.current?.showModal()} aria-label="Enlarge dashboard screenshot"><Maximize2 size={16}/><span>Enlarge</span></button></div>
                <img key={currentTour.image} src={currentTour.image} alt={currentTour.alt} loading="lazy"/>
              </div>
              <div className="clp-tour-copy" key={currentTour.title}>
                <h3>{currentTour.heading}</h3><p>{currentTour.detail}</p>
                <ul>{currentTour.points.map(point=><li key={point}><ChevronRight size={17}/>{point}</li>)}</ul>
                <a href={WORKSPACE} className="clp-text-link">Open the workspace <ArrowRight size={17}/></a>
              </div>
            </div>
          </div>
          <p className="clp-screenshot-note">Actual application screenshots from the synthetic historical dataset. Values shown are not live.</p>
          <dialog ref={lightbox} className="clp-lightbox" aria-label="Expanded Cargo AI screenshot" onClick={e=>{if(e.target===e.currentTarget)lightbox.current?.close()}}>
            <div><button type="button" aria-label="Close expanded screenshot" onClick={()=>lightbox.current?.close()}><X size={23}/></button><img src={currentTour.image} alt={currentTour.alt} loading="lazy"/></div>
          </dialog>
        </div>
      </section>
      <section id="workflow" className="clp-workflow">
        <div className="clp-wrap clp-workflow-grid">
          <div className="clp-workflow-visual">
            <img src={controlRoom} alt="Logistics operations team working in a control center overlooking a port" loading="lazy"/>
            <div className="clp-visual-caption"><span className="clp-caption-mark"><GitBranch size={22}/></span><div><strong>Hybrid agentic architecture</strong><p>AI reasoning. Deterministic tools. Human review.</p></div></div>
          </div>
          <div className="clp-workflow-copy">
            <h2>One question.<br/><span>A coordinated investigation.</span></h2>
            <p>From natural-language questions to explainable recommendations, follow the evidence at every step.</p>
            <ol className="clp-steps">
              {steps.map(({ icon: Icon, title, text }) => <li key={title}><span className="clp-step-icon"><Icon size={21}/></span><div><h3>{title}</h3><p>{text}</p></div></li>)}
            </ol>
          </div>
        </div>
      </section>
      <section id="live-logistics" className="clp-section clp-wrap clp-live">
        <div className="clp-section-heading">
          <h2>Explore logistics <span>in motion.</span></h2>
          <p>Explore our interactive 3D illustration of a connected freight terminal. Drag to rotate, zoom and watch the animated scene.</p>
        </div>
        <div className="clp-live-grid">
          <div className="clp-live-visual">
            {sceneOpen ? <iframe src={liveScene} title="Interactive simulated 3D cargo port" sandbox="allow-scripts" allow="fullscreen" className="clp-live-frame"/> :
              <div className="clp-live-poster"><img src={port} alt="Freight terminal with illuminated cranes and containers" loading="lazy"/><button type="button" className="clp-launch-scene" onClick={()=>setSceneOpen(true)}><span><Play size={27} fill="currentColor"/></span><strong>Launch interactive 3D</strong></button></div>}
          </div>
          <div className="clp-live-copy">
            <div className="clp-scene-emblem"><Rotate3D size={36}/></div>
            <h3>Discover the connected freight terminal.</h3>
            <p>A live WebGL model inspired by the same logistics scene on our sign-in screen. Explore the port, ships, road movements and aircraft in a fully interactive visual.</p>
            <ul><li><MousePointer2 size={18}/> Drag or use arrow keys to rotate</li><li><Rotate3D size={18}/> Auto rotate, zoom and reset view</li><li><Pause size={18}/> Pause motion whenever you want</li></ul>
            <button type="button" className="clp-button clp-button-gold" onClick={()=>setSceneOpen(v=>!v)} aria-expanded={sceneOpen}>{sceneOpen?'Close 3D scene':'Explore the 3D scene'} {sceneOpen?<X size={18}/>:<ArrowRight size={18}/>}</button>
            <p className="clp-screenshot-note">Interactive illustration, not live tracking. Requires WebGL.</p>
          </div>
        </div>
      </section>
      <section id="freight" className="clp-freight-section">
        <div className="clp-wrap clp-section">
          <div className="clp-section-heading"><h2>One connected <span>logistics ecosystem.</span></h2><p>Explore different transport environments. Cargo AI analyzes the operational records and recovery options available in its dataset.</p></div>
          <div className="clp-freight">
            <div className="clp-freight-media">
              <img key={currentMode.image} src={currentMode.image} alt={currentMode.alt} loading="lazy"/>
              <div className="clp-freight-caption" aria-live={playing?'off':'polite'}><h3>{currentMode.heading}</h3><p>{currentMode.text}</p></div>
            </div>
            <div className="clp-freight-controls">
              <div className="clp-mode-buttons" role="group" aria-label="Freight mode imagery">{freightModes.map(({title,icon:Icon},i)=><button key={title} type="button" aria-pressed={mode===i} onClick={()=>{setPlaying(false);setMode(i)}}><Icon size={24}/><span>{title}</span><ChevronRight size={17}/></button>)}</div>
              <button type="button" className="clp-slideshow" onClick={()=>setPlaying(v=>!v)} aria-pressed={playing}>{playing?<Pause size={17}/>:<Play size={17}/>} {playing?'Pause slideshow':'Play slideshow'}</button>
              <p className="clp-image-note">Concept imagery, not live location feeds.</p>
            </div>
          </div>
        </div>
      </section>
      <section className="clp-wrap clp-section clp-technology">
        <div className="clp-section-heading"><h2>Built to connect <span>AI and operations.</span></h2><p>A hybrid agentic architecture combines language understanding with structured evidence, rules and human judgment.</p></div>
        <div className="clp-tech-grid">
          <div><Network size={26}/><h3>AI reasoning</h3><p>Gemini for understanding and planning, LangChain for model and tool integration, LangGraph for workflow orchestration.</p></div>
          <div><Database size={26}/><h3>Data intelligence</h3><p>MySQL-compatible TiDB for structured records, FAISS for policy retrieval and SQLite for workflow checkpoints.</p></div>
          <div><GitBranch size={26}/><h3>Validation & tools</h3><p>Python tools and predefined business rules assess risk, inventory cover, cost and policy constraints.</p></div>
          <div><ShieldCheck size={26}/><h3>Human oversight</h3><p>Firebase authentication and role-based permissions control access, submission and simulated review.</p></div>
        </div>
      </section>
      <section id="trust" className="clp-section clp-wrap clp-trust">
        <div className="clp-trust-heading"><ShieldCheck size={31}/><h2>Intelligence with accountability.</h2></div>
        <div className="clp-trust-grid">
          <div><Database size={22}/><h3>Grounded in data</h3><p>Business records and retrieved policies support the analysis. Limitations are reported.</p></div>
          <div><ShieldCheck size={22}/><h3>Human approval</h3><p>Authorized reviewers decide whether to approve or reject eligible simulated proposals.</p></div>
          <div><Anchor size={22}/><h3>Secure access</h3><p>Invitation-only access and role-based permissions protect the existing application.</p></div>
        </div>
      </section>
      <section id="faq" className="clp-wrap clp-section clp-faq">
        <div className="clp-faq-intro"><h2>Frequently asked <span>questions.</span></h2><p>Know what Cargo AI can do and how to access it.</p></div>
        <div className="clp-faq-items">{questions.map(({question,answer})=><details key={question}><summary>{question}<ChevronDown size={19}/></summary><p>{answer}</p></details>)}</div>
      </section>
      <section className="clp-wrap clp-close">
        <div className="clp-close-inner">
          <div><h2>Make your next decision<br/>with confidence.</h2><p>Open the Cargo AI workspace to get started.</p></div>
          <a className="clp-button clp-button-gold clp-big-button" href={WORKSPACE}>Get started <ArrowRight size={20}/></a>
        </div>
        <p className="clp-disclaimer">Academic prototype using synthetic historical data. Recommendations are for human review; operational actions are simulated.</p>
      </section>
    </main>
    <footer className="clp-footer"><div className="clp-wrap clp-footer-inner"><Brand/><span>From disruption to decision.</span><a href={WORKSPACE}>Workspace sign in <ArrowRight size={15}/></a></div></footer>
  </div>
}
