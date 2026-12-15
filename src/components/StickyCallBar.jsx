import { Link, useLocation } from 'react-router-dom'
import './StickyCallBar.css'

const PHONE_DISPLAY = '(267) 357-8007'
const PHONE_HREF = 'tel:+12673578007'

function StickyCallBar() {
  const { pathname } = useLocation()
  const onContact = pathname === '/contact'

  return (
    <div className="sticky-call-bar" role="region" aria-label="Call BerksAI">
      <a href={PHONE_HREF} className="sticky-call-primary">
        Call {PHONE_DISPLAY}
      </a>
      {!onContact && (
        <Link to="/contact" className="sticky-call-secondary">
          Request a call back
        </Link>
      )}
    </div>
  )
}

export default StickyCallBar
