/* Real Travel Photography Mapping — VinWonders Phú Quốc (Wikimedia Commons CC + Unsplash License) */
(function (global) {
  // Clean ocean-sand SVG fallback if offline or external image unavailable
  const FALLBACK_SVG = "data:image/svg+xml," + encodeURIComponent(
    '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 500">' +
    '<rect width="800" height="500" fill="#E6F4FA"/>' +
    '<path d="M0 340 Q200 290 400 340 T800 340 L800 500 L0 500 Z" fill="#00B4D8" opacity="0.28"/>' +
    '<path d="M0 390 Q200 350 400 390 T800 390 L800 500 L0 500 Z" fill="#0077B6" opacity="0.35"/>' +
    '<circle cx="650" cy="110" r="46" fill="#FF8C42" opacity="0.85"/>' +
    '</svg>'
  );

  // Curated real & 3D photography URLs
  const PHOTOS = {
    // 3D Tropical VinWonders Phu Quoc Graphic Background (local asset)
    hero: '/assets/hero-3d-bg.jpg',
    castle: '/assets/hero-3d-bg.jpg',
    // Real Unsplash travel & theme park photography (Unsplash License)
    aquarium: 'https://images.unsplash.com/photo-1544551763-46a013bb70d5?auto=format&fit=crop&w=900&q=80',
    mermaid: 'https://images.unsplash.com/photo-1583212292454-1fe6229603b7?auto=format&fit=crop&w=900&q=80',
    waterpark: 'https://images.unsplash.com/photo-1575429198097-0414ec08e8cd?auto=format&fit=crop&w=900&q=80',
    waterslide: 'https://images.unsplash.com/photo-1519046904884-53103b34b206?auto=format&fit=crop&w=900&q=80',
    coaster: 'https://images.unsplash.com/photo-1513889961551-628c1e5e2ee9?auto=format&fit=crop&w=900&q=80',
    ferris: 'https://images.unsplash.com/photo-1567449303078-57ad995bd329?auto=format&fit=crop&w=900&q=80',
    fantasy: 'https://images.unsplash.com/photo-1505761671935-60b3a7427bad?auto=format&fit=crop&w=900&q=80',
    indoor: 'https://images.unsplash.com/photo-1511512578047-dfb367046420?auto=format&fit=crop&w=900&q=80',
    viking: 'https://images.unsplash.com/photo-1504280390367-361c6d9f38f4?auto=format&fit=crop&w=900&q=80',
    onceShow: 'https://images.unsplash.com/photo-1492684223066-81342ee5ff30?auto=format&fit=crop&w=900&q=80',
    dining: 'https://images.unsplash.com/photo-1555396273-367ea4eb4db5?auto=format&fit=crop&w=900&q=80',
    deepSeaDining: 'https://images.unsplash.com/photo-1517248135467-4c7edcad34c4?auto=format&fit=crop&w=900&q=80',
    buggy: 'https://images.unsplash.com/photo-1507525428034-b723cf961d3e?auto=format&fit=crop&w=900&q=80',
    photoSpot: 'https://commons.wikimedia.org/wiki/Special:FilePath/Vinpearl_Land_Beach.jpg?width=900',
  };

  const BY_ID = {
    A01: PHOTOS.castle,
    A02: PHOTOS.indoor,
    A03: PHOTOS.coaster,
    A04: PHOTOS.coaster,
    A05: PHOTOS.ferris,
    A06: PHOTOS.coaster,
    A07: PHOTOS.fantasy,
    A08: PHOTOS.fantasy,
    A09: PHOTOS.indoor,
    A10: PHOTOS.waterpark,
    A11: PHOTOS.waterslide,
    A12: PHOTOS.waterslide,
    A13: PHOTOS.viking,
    A14: PHOTOS.viking,
    A15: PHOTOS.aquarium,
    A16: PHOTOS.dining,
    A17: PHOTOS.deepSeaDining,
    S01: PHOTOS.mermaid,
    S02: PHOTOS.aquarium,
    S03: PHOTOS.mermaid,
    S04: PHOTOS.viking,
    S05: PHOTOS.fantasy,
    S06: PHOTOS.onceShow,
  };

  const BY_ZONE = {
    'Đại lộ Châu Âu': PHOTOS.castle,
    'Thế giới Phiêu Lưu': PHOTOS.coaster,
    'Thế giới Diệu Kỳ': PHOTOS.fantasy,
    'Thế giới Lốc Xoáy': PHOTOS.waterpark,
    'Làng Bí Mật': PHOTOS.viking,
    'Cung điện Hải Vương': PHOTOS.aquarium,
  };

  const PREFERENCES = [
    { id: 'aquarium', label: 'Khám phá thủy cung', prompt: 'thủy cung', img: PHOTOS.aquarium, defaultOn: true },
    { id: 'water', label: 'Công viên nước', prompt: 'công viên nước', img: PHOTOS.waterpark, defaultOn: true },
    { id: 'thrill', label: 'Trò chơi cảm giác mạnh', prompt: 'trò cảm giác mạnh', img: PHOTOS.coaster, defaultOn: false },
    { id: 'indoor', label: 'Hoạt động trong nhà', prompt: 'khu trong nhà mát mẻ', img: PHOTOS.indoor, defaultOn: false },
    { id: 'photo', label: 'Chụp ảnh', prompt: 'điểm chụp ảnh', img: PHOTOS.photoSpot, defaultOn: false },
    { id: 'once', label: 'Show ONCE', prompt: 'muốn xem show ONCE', img: PHOTOS.onceShow, defaultOn: true },
    { id: 'mermaid', label: 'Nàng tiên cá', prompt: 'muốn xem show nàng tiên cá', img: PHOTOS.mermaid, defaultOn: false },
    { id: 'buggy', label: 'Xe điện nội khu', prompt: 'thuê xe điện nội khu', img: PHOTOS.buggy, defaultOn: false },
  ];

  function getImageForItem(id, zone) {
    return BY_ID[id] || BY_ZONE[zone] || PHOTOS.castle;
  }

  global.Media = {
    PHOTOS,
    FALLBACK_SVG,
    PREFERENCES,
    getImageForItem,
  };
})(window);
