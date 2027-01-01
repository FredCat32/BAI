import { Link } from 'react-router-dom'
import { Helmet } from 'react-helmet-async'
import './Home.css'

function Home() {
  return (
    <div className="home-page">
      <Helmet>
        <title>BerksAI | AI Agents, Workflows, and Training | Reading, PA</title>
        <meta
          name="description"
          content="AI quoting and workflow automation, plus on-site AI training, for businesses in Reading, Berks County, Lancaster, and Eastern PA. Measured before and after."
        />
        <link rel="canonical" href="https://berksai.com/" />
        <meta property="og:title" content="BerksAI | AI Agents, Workflows, and Training | Reading, PA" />
        <meta property="og:description" content="AI quoting and workflow automation, plus on-site AI training, measured on your own work. Reading, Berks County, and Eastern PA." />
        <meta property="og:url" content="https://berksai.com/" />
        <meta property="og:type" content="website" />
      </Helmet>

      <section className="hero">
        <div className="container hero-inner">
          <p className="eyebrow">AI workflows &amp; training &middot; Reading, Berks County &amp; Eastern PA</p>
          <h1>Get real results from AI, measured on your own work.</h1>
          <p className="hero-subtitle">
            Whether your team already pays for AI tools or hasn't started, we find the
            repetitive work where AI is worth using, then train your people or build the
            tool, and measure the result before and after. If you're already paying for AI,
            that's how you protect the investment. We come to your office in Reading,
            across Berks County, and throughout Eastern Pennsylvania.
          </p>
          <div className="hero-actions">
            <Link to="/contact" className="cta-button">
              Book a free consultation
            </Link>
            <a href="tel:+12673578007" className="text-link">
              Or call (267) 357-8007
            </a>
          </div>
        </div>
      </section>


      <section className="feature" id="quoting-pilot">
        <div className="container feature-grid">
          <div>
            <p className="eyebrow">Quoting and workflow automation</p>
            <h2>How a quoting pilot works</h2>
            <p className="lead">
              If your team spends hours turning customer emails and documents into quotes,
              we start small and prove it on your own work. I'll show you a draft before you
              pay anything, and a person on your team approves every quote.
            </p>
          </div>
          <ul className="check-list">
            <li>
              <strong>A free first draft.</strong> Send me one request you've already
              quoted, with customer details removed. I'll send back a draft parts list in
              about 48 hours.
            </li>
            <li>
              <strong>Your people check it.</strong> Whoever normally builds the quote
              reviews the draft. We time it and count what it got wrong, so you see it for
              yourself.
            </li>
            <li>
              <strong>A no-strings pilot, agreed up front.</strong> If it looks useful, you
              try the real tool on your own requests. We settle scope, a baseline, and what
              counts as success first, and you're under no obligation to keep it.
            </li>
            <li>
              <strong>Then pricing and stock, from your own data.</strong> The pilot adds
              matching to your price list and inventory, on a defined set of requests.
            </li>
            <li>
              <strong>A written result and a clear next step.</strong> Keep it, expand it,
              or stop. If it didn't help, we'll say so.
            </li>
          </ul>
        </div>
      </section>

      <section className="feature alt" id="your-data">
        <div className="container feature-grid">
          <div>
            <h2>What happens to your data</h2>
            <p className="lead">
              Your quotes, prices, and customer information are yours. I'm local, you can
              call me, and I'll answer plainly before you share anything.
            </p>
          </div>
          <ul className="check-list">
            <li>
              <strong>You choose what to share.</strong> The free first draft needs one past
              request with customer details removed, and no price list or inventory data.
            </li>
            <li>
              <strong>You know where it goes.</strong> Before you share anything, I'll tell
              you which tools and services would see it.
            </li>
            <li>
              <strong>A person approves every quote.</strong> The tool prepares a draft.
              Nothing goes to your customer until someone on your team signs off.
            </li>
            <li>
              <strong>You can ask for it back.</strong> When a pilot ends, you can ask me to
              delete what you shared.
            </li>
          </ul>
        </div>
      </section>

      <section className="feature">
        <div className="container feature-grid">
          <div>
            <p className="eyebrow">On-site training</p>
            <h2>On-site prompt training for your team</h2>
            <p className="lead">
              We come to you. Hands-on sessions built around the work your team actually
              does, delivered by people experienced in AI training, with a focus on
              return on the tools you've already bought.
            </p>
          </div>
          <ul className="check-list">
            <li>
              <strong>Aimed at ROI.</strong> We start with the tasks that cost your team the
              most time and train against those first, so the payoff is easy to see.
            </li>
            <li>
              <strong>Prompts for your real tasks.</strong> Emails, proposals, reports,
              customer replies, and whatever else eats your week.
            </li>
            <li>
              <strong>A shared prompt library.</strong> Tested templates your whole team
              can reuse, so results don't depend on who happens to be good at it.
            </li>
            <li>
              <strong>Knowing the limits.</strong> Where AI is reliable, where it makes
              things up, and what should never go into a chat window.
            </li>
            <li>
              <strong>Written reference.</strong> Everything documented so training
              sticks after the session ends.
            </li>
          </ul>
        </div>
      </section>

      <section className="feature alt">
        <div className="container feature-grid">
          <div>
            <h2>We measure it, so nobody is guessing</h2>
            <p className="lead">
              Before we train anyone, we look at how your team works today. Afterward,
              we check again. You see what changed and what didn't. Sometimes the right
              answer is a better prompt, a different tool, or no AI at all, and we'll
              say so.
            </p>
          </div>
          <ul className="check-list">
            <li>
              <strong>A look at what's in use today.</strong> Which AI tools your team has,
              who uses them, what for, and which ones are going unused.
            </li>
            <li>
              <strong>A baseline on real tasks.</strong> We time a few routine tasks and
              note how much rework they need, so there's something to compare against.
            </li>
            <li>
              <strong>Training on those same tasks.</strong> Hands-on, built around your
              own emails, documents, and procedures.
            </li>
            <li>
              <strong>A follow-up measurement.</strong> Time, rework, and quality on the
              same tasks, plus how often the tools are actually used, in a short written
              summary.
            </li>
            <li>
              <strong>A clear next step.</strong> More training, a different tool, or
              nothing further. If something didn't help, we'll tell you to drop it.
            </li>
          </ul>
        </div>
      </section>

      <section className="tools-strip">
        <div className="container">
          <p className="tools-label">Training on the tools your business already uses</p>
          <ul className="tools-list">
            <li>Microsoft Copilot</li>
            <li>ChatGPT</li>
            <li>Claude &amp; Cowork</li>
            <li>Google Gemini</li>
            <li>Grok</li>
            <li>GitHub Copilot</li>
            <li>Perplexity</li>
          </ul>
          <Link to="/tech" className="text-link">See all tools we support &rarr;</Link>
        </div>
      </section>

      <section className="services">
        <div className="container">
          <h2>The full range of AI services</h2>
          <p className="section-intro">
            Quoting and workflow come first, with training alongside. When something is
            worth building, we can take that on too.
          </p>
          <div className="services-grid">
            <div className="service-card">
              <h3>Quote drafting</h3>
              <p>
                Turn customer emails and attachments into a draft quote for your team to review and approve.
              </p>
            </div>
            <div className="service-card">
              <h3>Fast replies to new inquiries</h3>
              <p>
                New web and email inquiries get a prompt reply and the right follow-up questions, so leads don't go cold.
              </p>
            </div>
            <div className="service-card">
              <h3>Missed-call text back</h3>
              <p>
                When a call goes unanswered, the caller gets a text and your team sees it.
              </p>
            </div>
            <div className="service-card">
              <h3>AI receptionist</h3>
              <p>
                An automated assistant answers calls, takes messages, and passes booking requests to your team. Callers are told it's an assistant, and a person follows up.
              </p>
            </div>
            <div className="service-card">
              <h3>Appointment reminders</h3>
              <p>
                Reminders and rebooking messages that cut down on no-shows.
              </p>
            </div>
            <div className="service-card">
              <h3>Follow-up on open quotes</h3>
              <p>
                A nudge to customers who haven't answered yet, drafted for you to approve.
              </p>
            </div>
            <div className="service-card">
              <h3>Document processing</h3>
              <p>
                Pull structured information out of PDFs, invoices, contracts, and forms.
              </p>
            </div>
            <div className="service-card">
              <h3>Data &amp; reporting</h3>
              <p>
                Pull data from your different systems into one clean report or sheet, and connect the software behind it.
              </p>
            </div>
            <div className="service-card">
              <h3>Custom AI assistants</h3>
              <p>
                Chatbots and internal assistants trained on your own documents and policies.
              </p>
            </div>
            <div className="service-card">
              <h3>Training, strategy &amp; support</h3>
              <p>
                On-site training, ROI assessments, leadership briefings, and follow-up support when your team gets stuck.
              </p>
            </div>
          </div>
        </div>
      </section>

      <section className="feature alt">
        <div className="container">
          <div className="about-simple">
            <h2>Why work with BerksAI</h2>
            <ul className="value-list">
              <li>
                <strong>We come to you:</strong> Based in Oley, with on-site training
                and consulting across Berks County and Eastern Pennsylvania.
              </li>
              <li>
                <strong>Practical focus:</strong> If it won't save you time or money,
                we'll say so.
              </li>
              <li>
                <strong>Built around your work:</strong> Training and solutions
                tailored to your business, not a template.
              </li>
              <li>
                <strong>Ongoing support:</strong> Questions don't stop when the
                engagement does.
              </li>
            </ul>
          </div>
        </div>
      </section>

      <section className="blog-highlight">
        <div className="container">
          <div className="blog-cta">
            <h2>From the blog</h2>
            <div className="featured-post">
              <h3>
                <Link to="/blog/faster-quotes-from-contractor-emails">
                  Faster Quotes: From Contractor Email to Priced Draft
                </Link>
              </h3>
              <p>
                How supply houses and contractors can use AI to turn a customer email into a
                priced draft quote, with a person approving every quote, and how to test it on
                one old request.
              </p>
              <Link to="/blog" className="blog-link">
                Read more articles &rarr;
              </Link>
            </div>
          </div>
        </div>
      </section>

      <section className="faq-section">
        <div className="container">
          <h2>Frequently asked questions</h2>
          <div className="faq-grid">
            <div className="faq-item">
              <h3>What areas does BerksAI serve?</h3>
              <p>
                We're based in Oley, PA and serve{' '}
                <Link to="/ai-training-reading-pa">Reading</Link> and all of Berks County,
                including Wyomissing, West Reading, and{' '}
                <Link to="/ai-training-kutztown-pa">Kutztown</Link>;{' '}
                <Link to="/ai-training-lancaster-pa">Lancaster</Link> and Lancaster
                County; Montgomery County (King of Prussia, Norristown); Philadelphia and
                the Main Line; and Lehigh, Chester, and Delaware counties. We also work
                remotely.
              </p>
            </div>

            <div className="faq-item">
              <h3>Do we need technical knowledge?</h3>
              <p>
                No. Training is aimed at non-technical staff, and we handle any
                technical implementation ourselves.
              </p>
            </div>

            <div className="faq-item">
              <h3>What types of businesses can benefit?</h3>
              <p>
                Any business where people spend time on writing, customer
                communication, scheduling, or data entry. A free consultation will tell
                you quickly whether AI is a good fit.
              </p>
            </div>

            <div className="faq-item">
              <h3>How do you measure results?</h3>
              <p>
                We time a few routine tasks before training and again afterward, and track
                rework, quality, and how often the tools get used. Results depend on your
                work, and we'll share what we find even when the improvement is small.
              </p>
            </div>

            <div className="faq-item">
              <h3>How do I get started?</h3>
              <p>
                Call <a href="tel:+12673578007">(267) 357-8007</a>, or{' '}
                <Link to="/contact">request a call back</Link>. The first
                conversation is free. We&apos;ll talk through your situation and
                outline next steps. No commitment required.
              </p>
            </div>
          </div>
        </div>
      </section>
    </div>
  )
}

export default Home
