# NeuraViz AI Challenge 2026–27: Stage 2 idea submission (draft)

**Format:** short online write-up covering (a) the problem and (b) how AI solves it. Solo only. One idea per person.
You can edit and resubmit until the idea is selected. **Deadline:** 31 Jan 2027, 11:59 PM IST.
**Judged on:** problem clarity, meaningful use of AI, feasibility, impact, and responsible AI.
Use the same email for registration and submission.

> Check the two estimates marked [verify] before you submit, and adjust anything that doesn't match your own view.
> Shortlisted ideas move to a detailed proposal and then a demo. I can build a working prototype if it reaches that stage.

---

## Title
**ShelfSense: an AI stock-keeper for India's kirana stores**

## (a) The problem
India's neighbourhood kirana stores (more than one crore of them [verify]) run almost entirely on the owner's memory. Owners reorder by eye. Fast-moving items run out on busy days, and slow items sit until they expire. Each stock-out is a sale lost to quick-commerce apps. Each expired packet is margin written off.

The owner has neither the time nor the tools for inventory software. Most existing tools assume barcode billing, which most small kiranas don't use. Yet nearly all of them already accept UPI, so the store generates digital sales data every day. Nobody turns that data into a stocking decision.

## (b) How AI solves it
ShelfSense works on the owner's phone with two inputs the store already has:

1. **A shelf photo once a day.** A computer-vision model recognises common FMCG packs and estimates how full each facing is. No barcodes or data entry are needed.
2. **UPI sales notifications.** A forecasting model combines the payment rhythm (time of day, weekday, month-end salary cycles, local festivals) with the photo-based stock levels to estimate what each product will sell over the next 3–7 days.

Each evening the owner gets **one WhatsApp message in their language**: *"Order tomorrow: 2 cartons Parle-G, 1 crate curd. Skip Maggi, 9 days of stock left."* With one tap it becomes an order to the owner's existing distributor.

**Why AI is essential:** a fixed reorder rule can't read a photo of a cluttered shelf, and it can't handle the festival and payday swings that drive kirana demand. The vision model and the demand model together do what an experienced stock manager would.

**Feasibility:** the pilot uses off-the-shelf vision models fine-tuned on about 500 top FMCG SKUs (stock-keeping units), with a simple gradient-boosted forecaster and a WhatsApp interface. It needs no new hardware. Success measure for a 50-store pilot: fewer stock-outs and less expired stock than the stores' own previous 30 days.

**Responsible AI:**
- Photos stay on the device after product recognition, and sales data is used only for that store's forecast.
- The owner always approves the order, because the AI only suggests it.
- Each suggestion comes with a plain reason ("sold 14 last Saturday"), so the owner can see why and overrule it.

**Impact:** fewer lost sales and less waste, which means higher income for millions of small family businesses. Better stocking also helps them compete with dark stores.

---

### Short version (if the form has a tight word limit, ~110 words)
Kirana owners reorder stock from memory, so they lose sales to stock-outs and margin to expired goods. ShelfSense uses two things a store already has: a daily shelf photo and UPI sales alerts. A vision model reads stock levels from the photo, and a demand model learns local patterns such as paydays and festivals. Each evening the owner gets one WhatsApp message in their language listing what to reorder, with a reason for each item and one-tap ordering to their distributor. Photos stay on the device and the owner always approves the order. No barcodes or hardware are needed, so it fits the corner shop that inventory software has ignored.
