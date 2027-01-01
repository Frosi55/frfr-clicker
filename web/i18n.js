const TEXT = {
  en: {
    dir: 'ltr',
    langSwitch: 'العربية',
    nav: { clicker: 'Clicker', settings: 'Settings', accounts: 'My accounts' },
    rules: 'Some online games forbid autoclickers and may ban accounts that use them. Check the game\'s rules before you use FrFr Clicker in it.',
    mini: { label: 'Mini', open: 'Switch to the small bar', pin: 'Keep on top of other windows', close: 'Back to the full window' },
    theme: { light: 'Light', auto: 'Match system', dark: 'Dark' },
    off: 'Off', on: 'On',
    state: {
      stopped: 'Stopped', starting: 'Starting…', running: 'Clicking',
      sub: (n, t) => `${n} clicks · ${t}`,
      subKeys: (n, t) => `${n} presses · ${t}`,
      startIn: 'Starts in 1 second. Move your mouse where it should click.',
      blocked: 'Waiting: move the mouse off FrFr Clicker. It never clicks on itself.',
      blockedKeys: 'Waiting: switch to the window that should get the key presses.'
    },
    go: { start: 'Start', stop: 'Stop' },
    stopHint: k => `${k} starts and stops it, even inside a game.`,
    stopHintHold: k => `Hold ${k} to click, let go to stop.`,
    reasons: {
      hotkey: 'Stopped with the hotkey.', button: 'Stopped with the Stop button.', alttab: 'Stopped because you pressed Alt + Tab.',
      corner: 'Stopped because the mouse went to the top-left corner.', released: 'Stopped because you let go of the hotkey.',
      limit_clicks: 'Done: reached the click limit.', limit_time: 'Done: reached the time limit.', closed: 'Stopped.'
    },
    notices: {
      same_key: 'The key to press can\'t be the same as the hotkey. Pick a different one.',
      corner_point: 'That spot is in the top-left corner, which is the emergency stop. Pick a different spot.'
    },
    units: { second: 'second', minute: 'minute', ms: 'milliseconds', s: 'seconds', min: 'minutes', seconds: 'seconds', minutes: 'minutes' },
    speed: {
      title: 'Click speed', rate: 'Rate', interval: 'Interval',
      desc: 'How fast it clicks: clicks per second, or the time between clicks.',
      per: 'clicks per', every: 'Every',
      gap: v => `= ${v} between clicks`, rateOf: v => `= ${v} clicks per second`
    },
    hotkey: {
      title: 'Hotkey', toggle: 'Toggle', hold: 'Hold',
      descToggle: 'Press once to start, press again to stop. Works while a game or any window is in front.',
      descHold: 'Clicks only while you hold the key down. Works while a game or any window is in front.',
      change: 'Change', cancel: 'Cancel', press: 'Press a key or a mouse side button…'
    },
    type: {
      title: 'What to press', mouse: 'Mouse', keyboard: 'Keyboard',
      left: 'Left', middle: 'Middle', right: 'Right', double: 'Double click',
      descMouse: 'Pick the mouse button to click.',
      descKey: 'Pick the keyboard key to press over and over.',
      change: 'Change', cancel: 'Cancel', press: 'Press the key…'
    },
    where: {
      title: 'Where to click', cursor: 'At the cursor', point: 'Fixed spot',
      descCursor: 'Clicks wherever your mouse is.',
      descPoint: 'Moves the mouse to this spot before every click.',
      descKey: 'Only for mouse clicks. Key presses go to the window in front.',
      pick: 'Pick spot', picking: 'Left-click the spot… (Esc to cancel)'
    },
    limit: {
      title: 'Limit', clicks: 'Clicks', time: 'Time', after: 'Stop after', clicksUnit: 'clicks',
      descOff: 'Keeps clicking until you stop it.',
      descClicks: 'Stops by itself after a number of clicks.',
      descTime: 'Stops by itself after some time.'
    },
    safety: {
      title: 'Ways to stop',
      stops: k => [
        `Press the hotkey (${k})`,
        'Press the Stop button',
        'Press Alt + Tab',
        'Move the mouse to the top-left corner of the screen'
      ]
    },
    set: {
      look: 'Look', theme: 'Theme', themeDesc: 'Light, dark, or the same as Windows.',
      lang: 'Language', langDesc: 'The language of the app.',
      indicator: 'On-screen status', overlay: 'Status box', overlayDesc: 'A small box on top of everything: green ACTIVE while clicking, red OFF when stopped. Clicks go through it.',
      corner: 'Corner', cornerDesc: 'Where the status box sits on the screen.',
      adminNote: 'If a game runs as admin, Windows blocks the hotkey there. Run FrFr Clicker as admin too in that case.',
      version: v => `FrFr Clicker ${v}`
    },
    corners: { tl: 'Top left', tr: 'Top right', bl: 'Bottom left', br: 'Bottom right' },
    acc: { title: 'My accounts', sub: 'Follow FrFr for more free tools.', open: 'Open', names: { tiktok: 'TikTok', instagram: 'Instagram', github: 'GitHub' } }
  },
  ar: {
    dir: 'rtl',
    langSwitch: 'English',
    nav: { clicker: 'الكليكر', settings: 'الإعدادات', accounts: 'حساباتي' },
    rules: 'بعض الألعاب الأونلاين تمنع الأوتو كلكر وممكن تبند الحساب اللي يستخدمه. شيك على قوانين اللعبة قبل ما تستخدم FrFr Clicker فيها.',
    mini: { label: 'مصغّر', open: 'حوّل للشريط الصغير', pin: 'خلّه فوق كل النوافذ', close: 'رجوع للنافذة الكاملة' },
    theme: { light: 'فاتح', auto: 'حسب الجهاز', dark: 'داكن' },
    off: 'طافي', on: 'شغال',
    state: {
      stopped: 'واقف', starting: 'يبدأ…', running: 'يضغط الحين',
      sub: (n, t) => `${n} ضغطة · ${t}`,
      subKeys: (n, t) => `${n} ضغطة زر · ${t}`,
      startIn: 'يبدأ بعد ثانية. ودّ الماوس للمكان اللي تبيه يضغط فيه.',
      blocked: 'ينتظر: ودّ الماوس برا FrFr Clicker، لأنه ما يضغط على نفسه أبد.',
      blockedKeys: 'ينتظر: روح للنافذة اللي تبي الأزرار تنضغط فيها.'
    },
    go: { start: 'تشغيل', stop: 'إيقاف' },
    stopHint: k => `${k} يشغّله ويوقفه، حتى وانت داخل اللعبة.`,
    stopHintHold: k => `امسك ${k} عشان يضغط، وفكّه عشان يوقف.`,
    reasons: {
      hotkey: 'وقف بزر الاختصار.', button: 'وقف بزر الإيقاف.', alttab: 'وقف لأنك ضغطت Alt + Tab.',
      corner: 'وقف لأن الماوس راح لزاوية الشاشة فوق يسار.', released: 'وقف لأنك فكّيت زر الاختصار.',
      limit_clicks: 'خلص: وصل لعدد الضغطات اللي حددته.', limit_time: 'خلص: وصل للوقت اللي حددته.', closed: 'وقف.'
    },
    notices: {
      same_key: 'الزر اللي يتكرر ما ينفع يكون نفس زر الاختصار. اختار زر ثاني.',
      corner_point: 'هذا المكان في زاوية الشاشة فوق يسار، وهي مخصصة للإيقاف. اختار مكان ثاني.'
    },
    units: { second: 'ثانية', minute: 'دقيقة', ms: 'ملي ثانية', s: 'ثانية', min: 'دقيقة', seconds: 'ثانية', minutes: 'دقيقة' },
    speed: {
      title: 'سرعة الضغط', rate: 'عدد', interval: 'مدة',
      desc: 'كم ضغطة في الثانية، أو كم الوقت بين كل ضغطة والثانية.',
      per: 'ضغطة في', every: 'كل',
      gap: v => `= ${v} بين كل ضغطة`, rateOf: v => `= ${v} ضغطة في الثانية`
    },
    hotkey: {
      title: 'زر الاختصار', toggle: 'تشغيل/إيقاف', hold: 'مسك',
      descToggle: 'تضغطه مرة يشتغل، ومرة ثانية يوقف. يشتغل حتى لو اللعبة أو أي نافذة ثانية قدام.',
      descHold: 'يضغط بس وانت ماسك الزر. يشتغل حتى لو اللعبة أو أي نافذة ثانية قدام.',
      change: 'تغيير', cancel: 'إلغاء', press: 'اضغط أي زر أو زر الماوس الجانبي…'
    },
    type: {
      title: 'وش يضغط', mouse: 'ماوس', keyboard: 'كيبورد',
      left: 'يسار', middle: 'وسط', right: 'يمين', double: 'دبل كلك',
      descMouse: 'اختار زر الماوس اللي يضغطه.',
      descKey: 'اختار زر الكيبورد اللي يتكرر ضغطه.',
      change: 'تغيير', cancel: 'إلغاء', press: 'اضغط الزر…'
    },
    where: {
      title: 'وين يضغط', cursor: 'مكان الماوس', point: 'مكان ثابت',
      descCursor: 'يضغط وين ما يكون الماوس.',
      descPoint: 'يودّي الماوس لهذا المكان قبل كل ضغطة.',
      descKey: 'للماوس بس. ضغطات الكيبورد تروح للنافذة اللي قدام.',
      pick: 'حدد المكان', picking: 'اضغط كلك يسار على المكان… (Esc للإلغاء)'
    },
    limit: {
      title: 'الحد', clicks: 'ضغطات', time: 'وقت', after: 'وقّف بعد', clicksUnit: 'ضغطة',
      descOff: 'يضغط لين توقفه انت.',
      descClicks: 'يوقف لحاله بعد عدد ضغطات.',
      descTime: 'يوقف لحاله بعد وقت معيّن.'
    },
    safety: {
      title: 'طرق الإيقاف',
      stops: k => [
        `اضغط زر الاختصار (${k})`,
        'اضغط زر الإيقاف',
        'اضغط Alt + Tab',
        'ودّ الماوس لزاوية الشاشة فوق يسار'
      ]
    },
    set: {
      look: 'الشكل', theme: 'الثيم', themeDesc: 'فاتح أو داكن أو نفس الويندوز.',
      lang: 'اللغة', langDesc: 'لغة البرنامج.',
      indicator: 'الحالة على الشاشة', overlay: 'مربع الحالة', overlayDesc: 'مربع صغير فوق كل شي: أخضر ACTIVE وهو يضغط، وأحمر OFF وهو واقف. الضغطات تعدي من خلاله.',
      corner: 'الزاوية', cornerDesc: 'وين يطلع مربع الحالة في الشاشة.',
      adminNote: 'إذا اللعبة شغالة كمدير، الويندوز يمنع زر الاختصار فيها. في هالحالة شغّل FrFr Clicker كمدير بعد.',
      version: v => `FrFr Clicker ${v}`
    },
    corners: { tl: 'فوق يسار', tr: 'فوق يمين', bl: 'تحت يسار', br: 'تحت يمين' },
    acc: { title: 'حساباتي', sub: 'تابع FrFr عشان تشوف أدوات مجانية أكثر.', open: 'فتح', names: { tiktok: 'تيك توك', instagram: 'انستقرام', github: 'GitHub' } }
  }
};
