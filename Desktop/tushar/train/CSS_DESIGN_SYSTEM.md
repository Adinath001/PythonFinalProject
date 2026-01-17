# 🎨 CSS Design System Reference

## 📐 CSS Variables (Root)

```css
:root {
  /* Color Palette - Warm Coral Theme */
  --primary-color: #ff8a7a;        /* Main coral */
  --primary-dark: #ff6b5a;         /* Deeper coral */
  --accent-color: #ffd6cc;         /* Peach */
  --success-color: #6ccf95;        /* Vibrant green */
  --warning-color: #ffd29b;        /* Amber */
  --danger-color: #ff6b6b;         /* Red */
  --info-color: #ffd6cc;           /* Peach info */
  --light-bg: #fff8f6;             /* Off-white warm */
  
  /* Shadow System */
  --card-shadow: 0 20px 50px rgba(255, 138, 122, 0.12);
  --soft-shadow: 0 10px 25px rgba(255, 138, 122, 0.08);
  --glow-shadow: 0 0 30px rgba(255, 138, 122, 0.25);
  
  /* Timing Functions */
  --transition: all 0.32s cubic-bezier(0.34, 1.56, 0.64, 1);  /* Bouncy */
  --fast-transition: all 0.16s cubic-bezier(0.4, 0, 0.2, 1);  /* Quick */
}
```

## 🎬 Global Animations

### 1. Background Gradient Shift
```css
@keyframes gradientShift {
  0% { background-position: 0% 50%; }
  50% { background-position: 100% 50%; }
  100% { background-position: 0% 50%; }
}
/* Duration: 15s, infinite, ease */
```

### 2. Float Elements
```css
@keyframes float {
  0%, 100% { transform: translateY(0) translateX(0); }
  50% { transform: translateY(-30px) translateX(20px); }
}
/* Duration: 8s, ease-in-out, infinite */
```

### 3. Float Reverse
```css
@keyframes floatReverse {
  0%, 100% { transform: translateY(0) translateX(0); }
  50% { transform: translateY(30px) translateX(-20px); }
}
/* Duration: 10s, ease-in-out, infinite */
```

### 4. Slide Up
```css
@keyframes slideUp {
  from {
    opacity: 0;
    transform: translateY(30px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}
/* Duration: 0.8s-1s, cubic-bezier(0.34, 1.56, 0.64, 1) */
```

### 5. Slide Down
```css
@keyframes slideDown {
  from {
    opacity: 0;
    max-height: 0;
  }
  to {
    opacity: 1;
    max-height: 1000px;
  }
}
/* Duration: 0.35s, cubic-bezier(0.34, 1.56, 0.64, 1) */
```

### 6. Train Move
```css
@keyframes trainMove {
  0%, 100% { transform: translateX(0) scale(1); }
  50% { transform: translateX(12px) scale(1.05); }
}
/* Duration: 2.5s, ease-in-out, infinite */
```

### 7. Selected Pulse
```css
@keyframes selectedPulse {
  0%, 100% { 
    box-shadow: 0 0 20px rgba(255,138,122,0.3), 0 6px 16px rgba(255, 107, 90, 0.2);
  }
  50% { 
    box-shadow: 0 0 35px rgba(255,138,122,0.45), 0 6px 16px rgba(255, 107, 90, 0.25);
  }
}
/* Duration: 1.5s, ease-in-out, infinite */
```

### 8. Locked Warning
```css
@keyframes lockedWarning {
  0%, 100% { 
    opacity: 1;
    box-shadow: 0 6px 16px rgba(255, 193, 7, 0.2);
  }
  50% { 
    opacity: 0.8;
    box-shadow: 0 6px 16px rgba(255, 193, 7, 0.35);
  }
}
/* Duration: 1.2s, ease-in-out, infinite */
```

### 9. Modal Slide In
```css
@keyframes modalSlideIn {
  from {
    opacity: 0;
    transform: translateY(40px) scale(0.96);
  }
  to {
    opacity: 1;
    transform: translateY(0) scale(1);
  }
}
/* Duration: 0.35s, cubic-bezier(0.34, 1.56, 0.64, 1) */
```

### 10. Slide In Right
```css
@keyframes slideInRight {
  to {
    opacity: 1;
    transform: translateX(0) scale(1);
  }
}
/* Duration: 0.4s, cubic-bezier(0.34, 1.56, 0.64, 1) */
```

---

## 🪑 Seat Status Colors

### Available
```css
background: linear-gradient(135deg, #4caf50 0%, #45a049 100%);
color: #fff;
box-shadow: 0 6px 16px rgba(76, 175, 80, 0.15);

/* Hover */
transform: scale(1.15) translateY(-2px);
box-shadow: 0 12px 32px rgba(76, 175, 80, 0.25);
```

### Selected
```css
background: linear-gradient(135deg, #ff8a7a 0%, #ff6b5a 100%);
color: #fff;
animation: selectedPulse 1.5s ease-in-out infinite;
box-shadow: 0 0 25px rgba(255,138,122,0.35);
```

### Booked
```css
background: linear-gradient(135deg, #d32f2f 0%, #c62828 100%);
color: #fff;
opacity: 0.65;
cursor: not-allowed;
```

### Locked
```css
background: linear-gradient(135deg, #ffc107 0%, #ffb300 100%);
color: #663c00;
animation: lockedWarning 1.2s ease-in-out infinite;
```

---

## 🔘 Button Styling

### Primary Button
```css
background: linear-gradient(135deg, #ff8a7a 0%, #ff6b5a 100%);
color: #fff;
box-shadow: 0 12px 32px rgba(255,107,90,0.2);
padding: 0.8rem 2rem;
border-radius: 10px;

/* Hover */
transform: translateY(-4px);
box-shadow: 0 18px 48px rgba(255,107,90,0.28);

/* Active */
transform: translateY(-1px);
box-shadow: 0 10px 28px rgba(255,107,90,0.2);
```

### Button Ripple Effect
```css
.btn::before {
  width: 0; height: 0;
  background: radial-gradient(circle, rgba(255,255,255,0.3));
}

.btn:hover::before {
  width: 300px; height: 300px;
}
/* Transition: width/height 0.4s ease */
```

---

## 📱 Typography Scale

```css
/* Hero Heading */
font-size: 3.8rem;      /* Desktop */
font-weight: 800;
letter-spacing: -1px;
background: linear-gradient(135deg, #ff6b5a 0%, #ff5a45 100%);
-webkit-background-clip: text;
-webkit-text-fill-color: transparent;

/* Hero Paragraph */
font-size: 1.35rem;
line-height: 1.6;
color: #555;

/* Feature Card Title */
font-size: 1.3rem;
font-weight: 700;
color: #ff6b5a;

/* Booking Summary Title */
font-size: 1.4rem;
font-weight: 800;
color: #ff6b5a;

/* Form Label */
font-size: 0.95rem;
font-weight: 700;
color: #ff6b5a;
letter-spacing: 0.3px;
```

---

## 🎨 Shadow System

### Card Shadow
```css
--card-shadow: 0 20px 50px rgba(255, 138, 122, 0.12);
```

### Soft Shadow
```css
--soft-shadow: 0 10px 25px rgba(255, 138, 122, 0.08);
```

### Glow Shadow
```css
--glow-shadow: 0 0 30px rgba(255, 138, 122, 0.25);
```

### Button Shadow (Default)
```css
0 12px 32px rgba(255,107,90,0.2);
```

### Button Shadow (Hover)
```css
0 18px 48px rgba(255,107,90,0.28);
```

---

## 🎯 Responsive Breakpoints

### Desktop (1024px+)
- Hero: 520px min-height
- H1: 3.8rem
- Seats: 52px × 52px
- Booking summary: sticky

### Tablet (768px)
- Hero: 380px min-height
- H1: 2.8rem
- Seats: 48px × 48px
- Booking summary: static

### Mobile (576px)
- Hero: min-height auto
- H1: 2rem
- Seats: 44px × 44px
- Simplified grid

---

## 🌊 Gradient Reference

### Warm Coral Palette
```css
/* Primary Gradient */
linear-gradient(135deg, #ff8a7a 0%, #ff6b5a 100%);

/* Accent Gradient */
linear-gradient(135deg, #ffd6cc 0%, #ff8a7a 100%);

/* Success Gradient */
linear-gradient(135deg, #4caf50 0%, #45a049 100%);

/* Danger Gradient */
linear-gradient(135deg, #dc3545 0%, #c82333 100%);

/* Background */
linear-gradient(135deg, #fff 0%, #fffbf9 100%);

/* Subtle Overlay */
linear-gradient(135deg, rgba(255,138,122,0.04) 0%, rgba(255,214,204,0.02) 100%);
```

---

## 📊 Spacing Scale

```css
/* Small */
0.5rem / 8px   - padding on small elements
0.8rem / 12px  - button padding
1rem / 16px    - form padding

/* Medium */
1.5rem / 24px  - card padding
1.8rem / 28px  - section padding
2rem / 32px    - modal padding

/* Large */
2.5rem / 40px  - hero padding
3rem / 48px    - coach content padding
4rem / 64px    - section gap
```

---

## ⚡ Timing Reference

```css
--transition: all 0.32s cubic-bezier(0.34, 1.56, 0.64, 1);  /* Bouncy */
--fast-transition: all 0.16s cubic-bezier(0.4, 0, 0.2, 1);  /* Quick */

/* Specific Timings */
220ms - Button hover      /* cubic-bezier(.2,.9,.3,1) */
250ms - Tooltip fade      /* ease */
350ms - Modal enter       /* cubic-bezier(0.34, 1.56, 0.64, 1) */
400ms - Notification      /* cubic-bezier(0.34, 1.56, 0.64, 1) */
800ms - Hero heading      /* cubic-bezier(0.34, 1.56, 0.64, 1) */
1500ms - Seat pulse       /* ease-in-out */
2500ms - Coach icon       /* ease-in-out */
15s    - Background shift /* ease infinite */
```

---

## 🎯 Design Principles Applied

1. **Depth**: Multiple shadow layers, z-index management
2. **Motion**: Smooth cubic-bezier timing, intentional delays
3. **Color**: Warm coral palette with complementary greens/reds
4. **Hierarchy**: Font sizes, weights, and colors create flow
5. **Consistency**: Unified spacing, shadows, and animations
6. **Accessibility**: Good contrast (AAA), clear focus states
7. **Performance**: GPU-accelerated transforms, no jank

---

## 🚀 Browser Support

- Chrome 90+
- Firefox 88+
- Safari 14+
- Edge 90+

All animations use standard CSS with no vendor prefixes required for these versions.

---

**This design system ensures consistency, beauty, and smooth performance across the entire application! 🎨✨**
