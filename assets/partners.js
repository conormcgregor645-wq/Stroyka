/*
 * Партнёрские ссылки: блок «Купить …» под каждым калькулятором.
 *
 * links — партнёрские ссылки Максидома (через uuwgc.com). Все ссылки на
 *         покупку должны вести через партнёрскую сеть, не напрямую на maxidom.ru.
 * pages — что показывать на каждом калькуляторе: main — большая кнопка,
 *         extra — маленькие кнопки под ней [ключ ссылки, подпись].
 * advertiser, inn — для маркировки «Реклама». erid берётся из параметра
 *         erid каждой ссылки автоматически.
 */
window.SHOP = {
  id: "maxidom",
  button: "Купить в Максидоме",
  advertiser: "ООО МАКСИДОМ",
  inn: "7804064663",
  links: {
    PLITKA: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Fplitka%2F",
    KLEY_PLITOCHNY: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Fklei-dlya-plitki-keramicheskoy-i-keramogranita%2F",
    ZATIRKA: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Fzatirki-dlya-plitki-keramicheskoy-i-keramogranita%2F",
    OBOI: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Foboi%2F",
    KRASKA: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Fkraski-dlya-sten-i-potolkov%2F",
    GRUNTOVKA: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Fgruntovka%2F",
    LAMINAT: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Flaminat%2F",
    GIPSOKARTON: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Fgipsokarton%2F",
    // Наливной пол — раздел «Строительные материалы».
    NALIVNOY_POL: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Fstroitelnye-materialy%2F",
    // Штукатурка, шпаклёвка, утеплитель, стяжка, кирпич — раздел «Строительные материалы».
    OSTALNOE: "https://uuwgc.com/g/vw6dqabpgkfe6c34cc86b6a2cdd7f0/?erid=25H8d7vbP8SRTvH4HtSZJ1&ulp=https%3A%2F%2Fwww.maxidom.ru%2Fcatalog%2Fstroitelnye-materialy%2F"
  },
  pages: {
    tile: { main: "PLITKA", extra: [["KLEY_PLITOCHNY", "Клей для плитки"], ["ZATIRKA", "Затирка"]] },
    wallpaper: { main: "OBOI" },
    paint: { main: "KRASKA", extra: [["GRUNTOVKA", "Грунтовка"]] },
    laminate: { main: "LAMINAT" },
    drywall: { main: "GIPSOKARTON" },
    plaster: { main: "OSTALNOE" },
    putty: { main: "OSTALNOE" },
    insulation: { main: "OSTALNOE" },
    screed: { main: "OSTALNOE" },
    brick: { main: "OSTALNOE" },
    selflevel: { main: "NALIVNOY_POL", extra: [["GRUNTOVKA", "Грунтовка"]] }
  }
};

/*
 * AM.PM — сантехника (оплата за клики, CPC). Отдельный магазин со своей маркировкой:
 * его кнопки и строка «Реклама. …» стоят отдельно под блоком Максидома.
 * Подписи кнопок — обязательно с названием магазина (правила CPC).
 * pages — на каких калькуляторах показывать: [ключ ссылки, подпись].
 */
window.SHOP_AMPM = {
  id: "ampm",
  title: "Сантехника для ванной",
  advertiser: "ООО «ЭКСТРА МАСТЕР»",
  inn: "7743213001",
  links: {
    AMPM_SANTEHNIKA: "https://yyczo.com/c/we7urcypbvfe6c34cc86bf06c3ed2a/?erid=2bL9aMPo2e49hMef4rrTymdJeK&ulp=https%3A%2F%2Fampm-store.ru%2F",
    AMPM_SMESITELI: "https://yyczo.com/c/we7urcypbvfe6c34cc86bf06c3ed2a/?erid=2bL9aMPo2e49hMef4rrTymdJeK&ulp=https%3A%2F%2Fampm-store.ru%2Fsmesiteli%2F",
    AMPM_VANNY: "https://yyczo.com/c/we7urcypbvfe6c34cc86bf06c3ed2a/?erid=2bL9aMPo2e49hMef4rrTymdJeK&ulp=https%3A%2F%2Fampm-store.ru%2Fvanny%2F",
    AMPM_MEBEL: "https://yyczo.com/c/we7urcypbvfe6c34cc86bf06c3ed2a/?erid=2bL9aMPo2e49hMef4rrTymdJeK&ulp=https%3A%2F%2Fampm-store.ru%2Fmebel-dlya-vannoy%2F"
  },
  pages: {
    tile: [["AMPM_SANTEHNIKA", "Сантехника AM.PM"]]
  }
};

/*
 * Кувалда — инструмент (оплата за клики, CPC). Своя строка и своя маркировка под блоком Максидома.
 * Подписи кнопок — обязательно с названием магазина (правила CPC). Кликать по ссылкам самим нельзя.
 */
window.SHOP_KUVALDA = {
  id: "kuvalda",
  title: "Инструмент для работы",
  advertiser: "ООО «ЭнтузиастС»",
  inn: "6319060894",
  links: {
    KUV_PLITKA: "https://xyowz.com/c/dd1xqmppoofe6c34cc86192458126a/?erid=2bL9aMPo2e49hMef4rrU6Hf9SQ&ulp=https%3A%2F%2Fwww.kuvalda.ru%2Fcatalog%2F5468%2F",
    KUV_MALYARNY: "https://xyowz.com/c/dd1xqmppoofe6c34cc86192458126a/?erid=2bL9aMPo2e49hMef4rrU6Hf9SQ&ulp=https%3A%2F%2Fwww.kuvalda.ru%2Fcatalog%2F3556%2F",
    KUV_SHTUKATURNY: "https://xyowz.com/c/dd1xqmppoofe6c34cc86192458126a/?erid=2bL9aMPo2e49hMef4rrU6Hf9SQ&ulp=https%3A%2F%2Fwww.kuvalda.ru%2Fcatalog%2F3516%2F",
    KUV_BETON: "https://xyowz.com/c/dd1xqmppoofe6c34cc86192458126a/?erid=2bL9aMPo2e49hMef4rrU6Hf9SQ&ulp=https%3A%2F%2Fwww.kuvalda.ru%2Fcatalog%2F5087%2F"
  },
  pages: {
    tile: [["KUV_PLITKA", "Инструмент для плитки — Кувалда"]],
    paint: [["KUV_MALYARNY", "Малярный инструмент — Кувалда"]],
    wallpaper: [["KUV_MALYARNY", "Малярный инструмент — Кувалда"]],
    plaster: [["KUV_SHTUKATURNY", "Инструмент для штукатурки — Кувалда"]],
    putty: [["KUV_SHTUKATURNY", "Инструмент для штукатурки — Кувалда"]],
    drywall: [["KUV_SHTUKATURNY", "Инструмент для отделки — Кувалда"]],
    screed: [["KUV_BETON", "Оборудование для раствора — Кувалда"]],
    brick: [["KUV_BETON", "Оборудование для раствора — Кувалда"]],
    selflevel: [["KUV_BETON", "Оборудование для раствора — Кувалда"]]
  }
};
