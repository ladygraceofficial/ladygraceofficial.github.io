/*
 ZiA - ملف المنتجات السهل
 لإضافة منتج: انسخ قالب منتج كامل، غيّر id إلى رقم جديد، وعدّل الاسم والسعر والصور.
 ارفع صورك داخل مجلد images في GitHub، ثم اكتب مساراتها مثل images/hoodie-05-front.webp
 لو لم تضف صورًا، سيظهر رسم تجريبي بدلًا منها.

 كل منتج هنا لون واحد بس: لونه في colors، وصوره في images (وش / ضهر / جنب).
 لما تيجي صورة الهودي الحقيقية: حط مسارها في images بدل الملف المبدئي، سطر واحد لكل صورة.
*/
window.ZIA_PRODUCTS = [
  {
    id: 1,
    name: "ZiA Black Hoodie",
    price: 800,
    tag: "جديد",
    desc: "هودي أسود بشعار ZiA",
    sizes: ["S", "M", "L", "XL", "XXL"],
    colors: [
      { name: "أسود", hex: "#1b1f26" }
    ],
    images: [
      "images/hoodie-black-front.webp",
      "images/hoodie-black-back.webp",
      "images/hoodie-black-side.webp"
    ]
  },
  {
    id: 2,
    name: "ZiA Navy Hoodie",
    price: 800,
    tag: "جديد",
    desc: "هودي كحلي بتصميم هادي",
    sizes: ["S", "M", "L", "XL", "XXL"],
    colors: [
      { name: "كحلي", hex: "#25394e" }
    ],
    images: [
      "images/hoodie-navy-front.webp",
      "images/hoodie-navy-back.webp",
      "images/hoodie-navy-side.webp"
    ]
  },
  {
    id: 3,
    name: "ZiA Grey Hoodie",
    price: 800,
    tag: "جديد",
    desc: "هودي رمادي يناسب كل يوم",
    sizes: ["S", "M", "L", "XL", "XXL"],
    colors: [
      { name: "رمادي", hex: "#9aa4ae" }
    ],
    images: [
      "images/hoodie-grey-front.webp",
      "images/hoodie-grey-back.webp",
      "images/hoodie-grey-side.webp"
    ]
  },
  {
    id: 4,
    name: "ZiA Pink Hoodie",
    price: 800,
    tag: "مميز",
    desc: "هودي بينك بلون جريء",
    sizes: ["S", "M", "L", "XL", "XXL"],
    colors: [
      { name: "بينك", hex: "#e8a3b8" }
    ],
    images: [
      "images/hoodie-pink-front.webp",
      "images/hoodie-pink-back.webp",
      "images/hoodie-pink-side.webp"
    ]
  }
];
