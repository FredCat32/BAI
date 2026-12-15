import { useState } from 'react'
import { Helmet } from 'react-helmet-async'
import './Contact.css'

const CONTACT_EMAIL = 'matthew.irving@berksai.com'
const PHONE_DISPLAY = '(267) 357-8007'
const PHONE_HREF = 'tel:+12673578007'

async function submitLead(payload) {
  const accessKey = import.meta.env.VITE_WEB3FORMS_ACCESS_KEY

  if (accessKey) {
    const response = await fetch('https://api.web3forms.com/submit', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        Accept: 'application/json',
      },
      body: JSON.stringify({
        access_key: accessKey,
        subject: `BerksAI consult request: ${payload.business || payload.name}`,
        from_name: payload.name,
        ...payload,
      }),
    })
    const data = await response.json()
    if (!response.ok || !data.success) {
      throw new Error(data.message || 'Could not send your request.')
    }
    return
  }

  // Fallback when Web3Forms is not configured (works after one email confirmation).
  const response = await fetch(`https://formsubmit.co/ajax/${CONTACT_EMAIL}`, {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      Accept: 'application/json',
    },
    body: JSON.stringify({
      _subject: `BerksAI consult request: ${payload.business || payload.name}`,
      _template: 'table',
      ...payload,
    }),
  })
  const data = await response.json()
  if (!response.ok || data.success === 'false') {
    throw new Error(data.message || 'Could not send your request.')
  }
}

function Contact() {
  const [form, setForm] = useState({
    name: '',
    business: '',
    phone: '',
    email: '',
    tools: '',
    message: '',
    preferred: 'call',
  })
  const [status, setStatus] = useState('idle')
  const [error, setError] = useState('')

  const handleChange = (event) => {
    const { name, value } = event.target
    setForm((current) => ({ ...current, [name]: value }))
  }

  const handleSubmit = async (event) => {
    event.preventDefault()
    setStatus('submitting')
    setError('')

    try {
      await submitLead({
        name: form.name.trim(),
        business: form.business.trim(),
        phone: form.phone.trim(),
        email: form.email.trim(),
        tools: form.tools.trim() || 'Not specified',
        message: form.message.trim() || 'No additional details',
        preferred_contact: form.preferred,
      })
      setStatus('success')
      setForm({
        name: '',
        business: '',
        phone: '',
        email: '',
        tools: '',
        message: '',
        preferred: 'call',
      })
    } catch (err) {
      setStatus('error')
      setError(
        err instanceof Error
          ? err.message
          : 'Something went wrong. Please call or email instead.'
      )
    }
  }

  return (
    <div className="contact-page">
      <Helmet>
        <title>Contact BerksAI | Free AI Consultation | Berks County, PA</title>
        <meta
          name="description"
          content="Book a free AI consultation with BerksAI. On-site prompt training for Berks County businesses. Call (267) 357-8007 or request a call back."
        />
        <link rel="canonical" href="https://berksai.com/contact" />
        <meta property="og:title" content="Contact BerksAI | Free AI Consultation" />
        <meta
          property="og:description"
          content="Book a free consultation on on-site AI prompt training for Berks County businesses."
        />
        <meta property="og:url" content="https://berksai.com/contact" />
      </Helmet>

      <div className="container">
        <div className="contact-content">
          <p className="contact-eyebrow">Free first conversation</p>
          <h1>Get more out of the AI you already pay for</h1>
          <p className="contact-intro">
            Tell us about your team and we&apos;ll call you back. Or skip the form and
            call now. Based in Oley, on-site across Berks County and Eastern Pennsylvania.
          </p>

          <div className="contact-actions">
            <a href={PHONE_HREF} className="cta-button-large">
              Call {PHONE_DISPLAY}
            </a>
            <a
              href={`mailto:${CONTACT_EMAIL}?subject=Free%20consultation%20request`}
              className="cta-button-secondary"
            >
              Email instead
            </a>
          </div>

          <div className="contact-panel">
            <h2>Request a call back</h2>
            <p className="contact-panel-copy">
              Prefer we reach out? Leave your details. Phone is the fastest path for
              most Berks County businesses.
            </p>

            {status === 'success' ? (
              <div className="contact-success" role="status">
                <h3>Request received</h3>
                <p>
                  Thanks. Matthew will follow up soon. If you need something sooner,
                  call <a href={PHONE_HREF}>{PHONE_DISPLAY}</a>.
                </p>
                <button
                  type="button"
                  className="cta-button-secondary"
                  onClick={() => setStatus('idle')}
                >
                  Send another request
                </button>
              </div>
            ) : (
              <form className="contact-form" onSubmit={handleSubmit} noValidate>
                <div className="form-row">
                  <label htmlFor="name">
                    Your name
                    <input
                      id="name"
                      name="name"
                      type="text"
                      autoComplete="name"
                      required
                      value={form.name}
                      onChange={handleChange}
                    />
                  </label>
                  <label htmlFor="business">
                    Business name
                    <input
                      id="business"
                      name="business"
                      type="text"
                      autoComplete="organization"
                      required
                      value={form.business}
                      onChange={handleChange}
                    />
                  </label>
                </div>

                <div className="form-row">
                  <label htmlFor="phone">
                    Phone
                    <input
                      id="phone"
                      name="phone"
                      type="tel"
                      autoComplete="tel"
                      required
                      value={form.phone}
                      onChange={handleChange}
                      placeholder="(610) 555-0123"
                    />
                  </label>
                  <label htmlFor="email">
                    Email
                    <input
                      id="email"
                      name="email"
                      type="email"
                      autoComplete="email"
                      required
                      value={form.email}
                      onChange={handleChange}
                    />
                  </label>
                </div>

                <label htmlFor="tools">
                  AI tools you already use (optional)
                  <input
                    id="tools"
                    name="tools"
                    type="text"
                    value={form.tools}
                    onChange={handleChange}
                    placeholder="Copilot, ChatGPT, Claude, Gemini…"
                  />
                </label>

                <fieldset className="preferred-contact">
                  <legend>Preferred follow-up</legend>
                  <label className="radio-option">
                    <input
                      type="radio"
                      name="preferred"
                      value="call"
                      checked={form.preferred === 'call'}
                      onChange={handleChange}
                    />
                    Call me
                  </label>
                  <label className="radio-option">
                    <input
                      type="radio"
                      name="preferred"
                      value="email"
                      checked={form.preferred === 'email'}
                      onChange={handleChange}
                    />
                    Email me
                  </label>
                  <label className="radio-option">
                    <input
                      type="radio"
                      name="preferred"
                      value="either"
                      checked={form.preferred === 'either'}
                      onChange={handleChange}
                    />
                    Either
                  </label>
                </fieldset>

                <label htmlFor="message">
                  What should we talk about? (optional)
                  <textarea
                    id="message"
                    name="message"
                    rows={4}
                    value={form.message}
                    onChange={handleChange}
                    placeholder="Team size, tools you pay for, what is eating the most time…"
                  />
                </label>

                {status === 'error' && (
                  <p className="form-error" role="alert">
                    {error} You can also call{' '}
                    <a href={PHONE_HREF}>{PHONE_DISPLAY}</a> or email{' '}
                    <a href={`mailto:${CONTACT_EMAIL}`}>{CONTACT_EMAIL}</a>.
                  </p>
                )}

                <button
                  type="submit"
                  className="cta-button-large form-submit"
                  disabled={status === 'submitting'}
                >
                  {status === 'submitting' ? 'Sending…' : 'Request a free consultation'}
                </button>
              </form>
            )}
          </div>

          <div className="alternative-contact">
            <h3>Details</h3>
            <p>
              <strong>Email:</strong>{' '}
              <a href={`mailto:${CONTACT_EMAIL}`}>{CONTACT_EMAIL}</a>
            </p>
            <p>
              <strong>Phone:</strong> <a href={PHONE_HREF}>{PHONE_DISPLAY}</a>
            </p>
            <p>
              <strong>Location:</strong> Oley, PA • On-site across Berks County and
              Eastern Pennsylvania
            </p>
          </div>
        </div>
      </div>
    </div>
  )
}

export default Contact
