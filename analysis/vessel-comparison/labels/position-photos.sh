# Ordinary Yale colour scans, literal crops in original pixels. Run from the project root.
set -eu
out=analysis/vessel-comparison/labels
vips crop images/161_88r_1037112.tif "$out/positions-v02.png" 510 1306 200 124
vips crop images/162_88v_and_89r_1006233.tif "$out/positions-v11.png" 5480 1170 200 124
vips crop images/181_102v_part_1006252.tif "$out/positions-v43.png" 403 2112 200 124
vips crop images/156_85r_part_86v_part_part_of_85-86_foldout_1006229.tif "$out/positions-156.png" 6432 3066 200 124
vips crop images/079_40r_1006152.tif "$out/context-40a.png" 1425 955 380 130
vips crop images/079_40r_1006152.tif "$out/context-40b.png" 1728 1013 380 130
vips crop images/086_43v_1006159.tif "$out/context-43.png" 1920 410 380 130
vips crop images/092_46v_1006165.tif "$out/context-46.png" 1650 625 265 130
vips crop images/150_82v_1006223.tif "$out/context-82.png" 1926 1712 298 130
vips crop images/154_84v_1006227.tif "$out/context-84a.png" 578 1550 255 110
vips crop images/154_84v_1006227.tif "$out/context-84b.png" 1635 1488 255 110
