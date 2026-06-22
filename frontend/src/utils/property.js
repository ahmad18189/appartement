export function formatPropertyPrice(item, store, isArabic, t) {
  if (!item) return "";

  const showPrice = item.show_price !== 0 && item.show_price !== false;
  if (!showPrice) {
    if (isArabic && item.price_label__ar_) return item.price_label__ar_;
    if (!isArabic && item.price_label__en_) return item.price_label__en_;
    return isArabic ? "تواصل معنا للسعر" : "Contact us for price";
  }

  let formatted = store.priceFormat(item.price);
  if (item.type?.includes("Rent")) {
    if (item.price_period === "Yearly") {
      formatted += isArabic ? " / سنة" : " / year";
    } else {
      formatted += isArabic ? " / شهر" : " / month";
    }
  }

  return formatted;
}
