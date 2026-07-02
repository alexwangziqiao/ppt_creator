import fs from "node:fs/promises";
import { Presentation, PresentationFile } from "@oai/artifact-tool";

const OUT = process.env.FINAL_PPTX || "outputs/deck.pptx";
const QA_DIR = process.env.QA_DIR || "work/presentations/qa";
const FONT = "微软雅黑";
const RED = "#C00000";
const DARK = "#111111";
const MUTED = "#666666";

async function writeBlob(path, blob) {
  await fs.writeFile(path, new Uint8Array(await blob.arrayBuffer()));
}

function noLine() {
  return { style: "solid", fill: "none", width: 0 };
}

function addText(slide, text, x, y, w, h, options = {}) {
  const box = slide.shapes.add({
    geometry: "textbox",
    position: { left: x, top: y, width: w, height: h },
    fill: "none",
    line: noLine(),
  });
  box.text = text;
  box.text.style = {
    fontSize: options.size ?? 18,
    bold: options.bold ?? false,
    color: options.color ?? DARK,
    alignment: options.align ?? "left",
    typeface: options.typeface ?? FONT,
  };
  return box;
}

function addLogoText(slide) {
  const mark = slide.shapes.add({
    geometry: "rect",
    position: { left: 1034, top: 29, width: 32, height: 32 },
    fill: RED,
    line: noLine(),
  });
  mark.name = "brand-mark";
  addText(slide, "南京银行", 1082, 24, 142, 26, { size: 21, bold: true, color: RED });
  addText(slide, "BANK OF NANJING", 1083, 52, 140, 18, { size: 9, color: MUTED });
}

function addTitle(slide, title) {
  addText(slide, title, 64, 28, 900, 58, { size: 28 });
  slide.shapes.add({
    geometry: "rect",
    position: { left: 64, top: 88, width: 70, height: 5 },
    fill: RED,
    line: noLine(),
  });
  addLogoText(slide);
}

async function main() {
  await fs.mkdir(QA_DIR, { recursive: true });
  const presentation = Presentation.create({
    slideSize: { width: 1280, height: 720 },
  });

  const cover = presentation.slides.add();
  cover.background.fill = "white";
  cover.shapes.add({
    geometry: "rect",
    position: { left: 0, top: 540, width: 1280, height: 180 },
    fill: RED,
    line: noLine(),
  });
  addText(cover, "中文银行主题PPT", 84, 170, 740, 72, {
    size: 42,
    bold: true,
    color: RED,
  });
  addText(cover, "使用 typeface 字段指定微软雅黑，避免导出后回落到 Calibri", 86, 260, 760, 34, {
    size: 20,
    color: DARK,
  });
  addText(cover, "2026", 1020, 590, 160, 42, { size: 28, bold: true, color: "white", align: "right" });

  const body = presentation.slides.add();
  body.background.fill = "white";
  addTitle(body, "示例页：正文、表格与注释均使用微软雅黑");
  addText(body, "关键规则", 90, 145, 220, 36, { size: 22, bold: true, color: RED });
  addText(body, "1. 文本框使用 text.style.typeface。\n2. 不要使用 fontFace 作为 artifact-tool 字段。\n3. 导出后抽查 PPTX XML，确认出现 typeface=\"微软雅黑\"。", 90, 198, 760, 150, {
    size: 20,
    color: DARK,
  });
  addText(body, "资料来源：ppt-creator skill template", 64, 670, 760, 24, {
    size: 12,
    color: MUTED,
  });

  for (const [index, slide] of presentation.slides.items.entries()) {
    const stem = `slide-${String(index + 1).padStart(2, "0")}`;
    await writeBlob(`${QA_DIR}/${stem}.png`, await presentation.export({ slide, format: "png", scale: 1 }));
    await fs.writeFile(`${QA_DIR}/${stem}.layout.json`, await (await slide.export({ format: "layout" })).text());
  }
  await writeBlob(`${QA_DIR}/deck-montage.webp`, await presentation.export({ format: "webp", montage: true, scale: 1 }));

  const pptx = await PresentationFile.exportPptx(presentation);
  await pptx.save(OUT);
  console.log(JSON.stringify({ out: OUT, slides: presentation.slides.items.length, qa: QA_DIR }, null, 2));
}

main().catch((error) => {
  console.error(error);
  process.exitCode = 1;
});
