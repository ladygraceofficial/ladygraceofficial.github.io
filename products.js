/*
 ZiA - ملف المنتجات السهل
 لإضافة منتج: انسخ قالب منتج كامل، غيّر id إلى رقم جديد، وعدّل الاسم والسعر والصور.
 ارفع صورك داخل مجلد images في GitHub، ثم اكتب مساراتها مثل images/hoodie-05-front.jpg
 لو لم تضف صورًا، سيظهر رسم تجريبي بدلًا منها.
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
      { name: "أسود", hex: "#101216" },
      { name: "كحلي", hex: "#25394e" },
      { name: "رمادي فاتح", hex: "#d9dfe6" }
    ],
    images: [
      "images/hoodie-black.png"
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
      { name: "رمادي", hex: "#9aa4ae" },
      { name: "أسود", hex: "#101216" },
      { name: "أبيض", hex: "#f4f4f4" }
    ],
    images: [
      "images/hoodie-navy.png"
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
      { name: "كحلي", hex: "#071426" },
      { name: "أزرق", hex: "#087ef0" },
      { name: "أبيض", hex: "#f4f4f4" }
    ],
    images: [
      "images/hoodie-grey.png"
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
      { name: "أسود", hex: "#101216" },
      { name: "رمادي غامق", hex: "#4c5967" },
      { name: "أزرق رمادي", hex: "#b4c8dd" }
    ],
    images: [
      "images/hoodie-pink.png"
    ]
  }
];
