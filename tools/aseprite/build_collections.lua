-- Run Aseprite -b --script-param root=<project> --script tools/aseprite/build_collections.lua
local root = assert(app.params.root, "Specify root") .. "/assets/art/"
for _,series in ipairs({"voyage","tarot"}) do
  local dir = root .. "sprites/" .. series .. "/"
  local dst = root .. "aseprite/" .. series .. "/"
  app.fs.makeAllDirectories(dst)
  for _,file in ipairs(app.fs.listFiles(dir)) do
    local id = file:match("^(stamp_.+)_art%.png$")
    if id and not app.fs.isFile(dst .. id .. ".aseprite") then
      local art = Image{fromFile=dir .. file}
      local w,h = art.width,art.height
      local template = string.format("%dx%d_%dx%d.aseprite",w//128,h//128,w,h)
      local s = app.open(root .. "aseprite/stamp-templates/stamps128-v3/" .. template)
      local found = false
      for _,layer in ipairs(s.layers) do
        if layer.name=="Example" or layer.name=="Corner guides" then layer.isVisible=false end
        if layer.name=="Art" then
          layer.isVisible=true
          local cel=layer:cel(1)
          if cel then
            cel.image=art
            cel.position=Point(0,0)
          else
            s:newCel(layer,1,art,Point(0,0))
          end
          found=true
        end
      end
      assert(found,"Art layer missing")
      s:saveAs(dst .. id .. ".aseprite")
      s:close()
    end
  end
end
