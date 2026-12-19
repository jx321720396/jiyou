local s = app.activeSprite
if not s or s.filename == "" then return app.alert("Save the .aseprite file first.") end
local path = app.fs.filePath(s.filename)
local stem = app.fs.fileTitle(s.filename)
local out = app.fs.joinPath(path,stem .. "_cut_" .. app.activeFrame.frameNumber .. ".png")
if app.fs.isFile(out) and app.alert{title="Stamp",text="Replace " .. out .. "?",buttons={"Replace","Cancel"}} ~= 1 then return end
local cut,guide
for _,l in ipairs(s.layers) do
  if l.name=="Cutout" then cut=l end
  if l.name=="Corner guides" then guide=l end
end
if not cut or not cut:cel(1) then return app.alert("Missing Cutout layer on frame 1.") end
local cel=cut:cel(1)
local cv,gv=cut.isVisible,guide and guide.isVisible
local ok,err=pcall(function()
  cut.isVisible=false
  if guide then guide.isVisible=false end
  local img=Image(s.spec)
  img:drawSprite(s,app.activeFrame.frameNumber)
  for it in cel.image:pixels() do
    if app.pixelColor.rgbaA(it())>0 then
      img:drawPixel(it.x+cel.position.x,it.y+cel.position.y,0)
    end
  end
  assert(img:saveAs(out),"PNG save failed")
end)
cut.isVisible=cv
if guide then guide.isVisible=gv end
if ok then app.alert(out) else app.alert(tostring(err)) end
