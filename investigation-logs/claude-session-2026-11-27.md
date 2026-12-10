# Claude session log (2026-11-27)
All commands below were run by Claude in its own sandbox (not in the user's Codespace), on a fresh clone of branch add-playable-maps. Outputs are verbatim.

### 2026-11-27T19:07:21Z — git state
```
$ git status --short --branch; git log --oneline -3; git remote -v
## add-playable-maps...origin/add-playable-maps
?? backups/
?? investigation-logs/
7c2ccaa Add Unity WebGL investigation log and reproducible commands
5ecf604 Add cooldown-based dash ability for both players
25e65fd Fix rooftop level script newline and controls text
origin	https://github.com/Mahmoudk47/Getaway-mod.git (fetch)
origin	https://github.com/Mahmoudk47/Getaway-mod.git (push)
[exit code 0]
```

### 2026-11-27T19:07:21Z — magic bytes of .unityweb files
```
$ for f in Build/*.unityweb; do echo $f; xxd -l 16 $f; done
Build/GetawayShootoutPoki.data.unityweb
00000000: 556e 6974 7957 6562 4461 7461 312e 3000  UnityWebData1.0.
Build/GetawayShootoutPoki.wasm.code.unityweb
00000000: 0061 736d 0100 0000 018d 21af 0360 027f  .asm......!..`..
Build/GetawayShootoutPoki.wasm.framework.unityweb
00000000: 0a76 6172 2055 6e69 7479 4d6f 6475 6c65  .var UnityModule
[exit code 0]
```

### 2026-11-27T19:07:21Z — tool versions
```
$ python3 --version; pip list 2>/dev/null | grep -iE 'unitypy|brotli|fmod|pillow' ; which brotli gzip node
Python 3.12.3
pillow                     13.0.0.post1
/usr/bin/gzip
/usr/bin/node
[exit code 1]
```

### 2026-11-27T19:07:27Z — install UnityPy
```
$ pip install UnityPy --break-system-packages 2>&1 | tail -3; pip list 2>/dev/null | grep -i unitypy
Successfully built tpk_ar
Installing collected packages: brotli, tpk_ar, texture2ddecoder, pyfmodex, lz4, fsspec, attrs, archspec, fmod_toolkit, etcpak, astc-encoder-py, UnityPy
Successfully installed UnityPy-1.25.4 archspec-0.2.8 astc-encoder-py-0.1.12 attrs-26.1.0 brotli-1.2.1 etcpak-0.9.15 fmod_toolkit-0.1.3 fsspec-2026.9.0 lz4-4.4.5 pyfmodex-0.7.2 texture2ddecoder-1.0.6 tpk_ar-0.2.4
UnityPy                    1.25.4
[exit code 0]
```

### 2026-11-27T19:07:35Z — unpack UnityWebData1.0 container (non-destructive, into /home/claude/work/extracted)
```
$ python3 /home/claude/work/unpack_data.py Build/GetawayShootoutPoki.data.unityweb /home/claude/work/extracted
   3419172  off=338        Resources/unity_default_resources
     33648  off=3419510    Managed/mono/4.0/machine.config
   2178728  off=3453158    Il2CppData/Metadata/global-metadata.dat
        62  off=5631886    boot.config
    461107  off=5631948    data.unity3d
     76761  off=6093055    resources.resource
   3180678  off=6169816    sharedassets0.resource
    300723  off=9350494    sharedassets1.resource
     24124  off=9651217    sharedassets2.resource
9 entries
[exit code 0]
```

### 2026-11-27T19:07:39Z — bundle header
```
$ xxd -l 64 data.unity3d; cat boot.config
00000000: 556e 6974 7946 5300 0000 0006 352e 782e  UnityFS.....5.x.
00000010: 7800 3230 3139 2e33 2e31 3066 3100 0000  x.2019.3.10f1...
00000020: 0000 0007 0933 0000 0176 0000 029e 0000  .....3...v......
00000030: 0043 1e00 0100 301b 0002 0700 42ca d800  .C....0.....B...
wait-for-native-debugger=0
vr-enabled=0
hdr-display-enabled=0
[exit code 0]
```

### 2026-11-27T19:07:39Z — UnityPy inventory of data.unity3d
```
$ python3 /home/claude/work/inv.py
files in env:
   /home/claude/work/extracted/data.unity3d BundleFile
5252 objects
    1046 GameObject
     851 MonoBehaviour
     785 Transform
     666 MonoScript
     474 SpriteRenderer
     269 Sprite
     261 RectTransform
     236 BoxCollider2D
     204 CanvasRenderer
      76 Animator
      43 Shader
      40 Texture2D
      34 AudioClip
      34 AudioSource
      32 Rigidbody2D
      27 AnimationClip
      22 AnimatorController
      20 ParticleSystem
      20 ParticleSystemRenderer
      13 PolygonCollider2D
      11 SpriteMask
       9 Material
       7 AreaEffector2D
       6 WheelJoint2D
       4 PreloadData
       4 PhysicsMaterial2D
       4 Camera
       4 FlareLayer
       4 Canvas
       3 LineRenderer
       3 AudioListener
       3 RenderSettings
       3 LightmapSettings
       3 NavMeshSettings
       3 TrailRenderer
       2 CircleCollider2D
       2 SortingGroup
       2 SurfaceEffector2D
       1 PlayerSettings
       1 InputManager
       1 TagManager
       1 AudioManager
       1 ScriptMapper
       1 MonoManager
       1 GraphicsSettings
       1 TimeManager
       1 DelayedCallManager
       1 PhysicsManager
       1 BuildSettings
       1 QualitySettings
       1 ResourceManager
       1 NavMeshProjectSettings
       1 Physics2DSettings
       1 RuntimeInitializeOnLoadManager
       1 UnityConnectSettings
       1 StreamingManager
       1 VFXManager
       1 Font
       1 CanvasGroup
       1 HingeJoint2D
[exit code 0]
```

### 2026-11-27T19:07:47Z — list inner serialized files + BuildSettings
```
$ python3 /home/claude/work/inv2.py
globalgamemanagers SerializedFile 2019.3f1 19
Resources/unity_builtin_extra SerializedFile 2019.3f1 40
globalgamemanagers.assets SerializedFile 2019.3f1 668
sharedassets0.assets SerializedFile 2019.3f1 278
level0 SerializedFile 2019.3f1 726
sharedassets1.assets SerializedFile 2019.3f1 2412
level1 SerializedFile 2019.3f1 638
sharedassets2.assets SerializedFile 2019.3f1 10
level2 SerializedFile 2019.3f1 220
resources.assets SerializedFile 2019.3f1 241

[... one 348139-char line (BuildSettings.__dict__ dump: runtimeClassHashes / scriptHashes) removed by Claude for readability ...]
Counter({'sharedassets1.assets': 2412, 'level0': 726, 'globalgamemanagers.assets': 668, 'level1': 638, 'sharedassets0.assets': 278, 'resources.assets': 241, 'level2': 220, 'unity_builtin_extra': 40, 'globalgamemanagers': 19, 'sharedassets2.assets': 10})
[... OUTPUT TRUNCATED BY CLAUDE: the BuildSettings dump printed ~hundreds of KB of runtimeClassHashes/scriptHashes. Only the meaningful fields are kept below. The command itself is unchanged and re-runnable.]
BuildSettings key fields: m_Version=2019.3.10f1, scenes=['Assets/Scenes/Menu.unity','Assets/Scenes/Game.unity','Assets/Scenes/Character Unlock.unity'], isDebugBuild=False, m_GraphicsAPIs=[11, 8]
[exit code 0]
```

### 2026-11-27T19:08:05Z — find Map_* GameObjects
```
$ python3 /home/claude/work/inv3.py 2>&1 | head -60
GameObjects: 1046
level0 3 'Map_Tower' active= True ncomp= 1
level0 18 'MapObj_RoofBox2' active= True ncomp= 3
level0 32 'MapObj_TubeC' active= True ncomp= 3
level0 44 'MapObj_TubeS (1)' active= True ncomp= 3
level0 46 'MapObj_OfficeTable' active= True ncomp= 3
level0 58 'MapObj_PaperStack2 (1)' active= True ncomp= 4
level0 71 'MapObj_RoofDoor' active= True ncomp= 4
level0 75 'MapObj_PaperStack2' active= True ncomp= 4
level0 76 'MapObj_TubeC (1)' active= True ncomp= 3
level0 77 'MapObj_TubeS' active= True ncomp= 3
level0 96 'MapObj_RoofSpinner1' active= True ncomp= 4
level0 113 'MapObj_RoofBox1 (1)' active= True ncomp= 3
level0 125 'MapObj_PaperStack1' active= True ncomp= 4
level0 137 'MapTiles_TowerWindow' active= True ncomp= 2
level0 152 'MapObj_OfficeChairH' active= True ncomp= 2
level0 155 'MapObj_RoofBox1' active= True ncomp= 3
sharedassets1.assets 193 'MapObj_Calender' active= True ncomp= 2
sharedassets1.assets 195 'MapObj_TrainWheel1 (1)' active= True ncomp= 3
sharedassets1.assets 201 'MapObj_Paper' active= True ncomp= 2
sharedassets1.assets 202 'MapObj_BusSeat (2)' active= True ncomp= 4
sharedassets1.assets 205 'MapTiles_Building3' active= True ncomp= 3
sharedassets1.assets 206 'MapObj_PaperStack1' active= True ncomp= 4
sharedassets1.assets 209 'MapTiles_TrainCart1' active= True ncomp= 3
sharedassets1.assets 210 'MapObj_Cubicle_WallH L2' active= True ncomp= 2
sharedassets1.assets 211 'MapTiles_BusWindow (1)' active= True ncomp= 2
sharedassets1.assets 212 'MapObj_Rail' active= True ncomp= 3
sharedassets1.assets 213 'MapObj_RoofBox1 (1)' active= True ncomp= 3
sharedassets1.assets 214 'MapObj_Plunger' active= True ncomp= 2
sharedassets1.assets 215 'MapObj_TrainWheelHolder' active= True ncomp= 2
sharedassets1.assets 217 'MapObj_Blackboard' active= True ncomp= 2
sharedassets1.assets 219 'MapObj_TrainBox' active= True ncomp= 2
sharedassets1.assets 220 'MapObj_SubwaySign' active= True ncomp= 2
sharedassets1.assets 221 'MapObj_TrainWheel1' active= True ncomp= 3
sharedassets1.assets 225 'MapObj_TrainWheelHolder' active= True ncomp= 2
sharedassets1.assets 226 'MapObj_TrainConnector' active= True ncomp= 2
sharedassets1.assets 227 'MapObj_TrainConnector (1)' active= True ncomp= 2
sharedassets1.assets 238 'MapObj_Box_2' active= True ncomp= 4
sharedassets1.assets 239 'MapObj_Computer3 (2)' active= True ncomp= 6
sharedassets1.assets 244 'MapObj_ExitSign' active= True ncomp= 2
sharedassets1.assets 248 'MapObj_BusSeat (5)' active= True ncomp= 4
sharedassets1.assets 252 'MapObj_BusSeat (4)' active= True ncomp= 2
sharedassets1.assets 257 'MapObj_BusTop' active= True ncomp= 3
sharedassets1.assets 258 'MapObj_TubeS' active= True ncomp= 3
sharedassets1.assets 259 'MapObj_TrainWheelHolder (1)' active= True ncomp= 2
sharedassets1.assets 261 'MapObj_TrainConnector' active= True ncomp= 2
sharedassets1.assets 265 'MapTiles_TunnelRamp' active= True ncomp= 2
sharedassets1.assets 268 'MapTiles_TunnelBackground' active= True ncomp= 2
sharedassets1.assets 269 'MapObj_TrainWheel1 (1)' active= True ncomp= 3
sharedassets1.assets 272 'MapObj_Manhole' active= True ncomp= 3
sharedassets1.assets 276 'MapObj_Marketbox' active= True ncomp= 2
sharedassets1.assets 277 'MapObj_BusSeat (3)' active= True ncomp= 4
sharedassets1.assets 279 'MapObj_BusSeat (1)' active= True ncomp= 2
sharedassets1.assets 281 'MapObj_TrainWheel1' active= True ncomp= 3
sharedassets1.assets 282 'MapObj_TrainConnector (1)' active= True ncomp= 2
sharedassets1.assets 283 'MapObj_TrainWheel1' active= True ncomp= 3
sharedassets1.assets 288 'MapTiles_Box (2)' active= True ncomp= 4
sharedassets1.assets 291 'MapObj_TrainConnector' active= True ncomp= 2
sharedassets1.assets 294 'MapTiles_TrainCart2' active= True ncomp= 3
sharedassets1.assets 299 'MapObj_TaxiWheel (1)' active= True ncomp= 2
[exit code 0]
```

### 2026-11-27T19:08:21Z — dump scene hierarchies of level0/1/2 to hier_*.txt
```
$ python3 /home/claude/work/hier.py 2>&1 | tail -5; wc -l /home/claude/work/hier_level*.txt; head -3 /home/claude/work/hier_level*.txt
  160 /home/claude/work/hier_level0.txt
  122 /home/claude/work/hier_level1.txt
   50 /home/claude/work/hier_level2.txt
  332 total
==> /home/claude/work/hier_level0.txt <==
# level0: 159 transforms, 14 roots
TitleShadow [Transform,Animator] pos=(0.50,-4.45)
  Shadow [Transform,SpriteRenderer] pos=(0.00,0.00)

==> /home/claude/work/hier_level1.txt <==
# level1: 121 transforms, 7 roots
EventSystem [Transform,MonoBehaviour,MonoBehaviour] pos=(0.00,0.00)
Main Camera [Transform,Camera,FlareLayer,AudioListener,MonoBehaviour] pos=(0.76,-0.34)

==> /home/claude/work/hier_level2.txt <==
# level2: 49 transforms, 7 roots
Helicopter [Transform,MonoBehaviour] pos=(0.36,-0.72)
  Helicopter_Body [Transform,SpriteRenderer,Animator] pos=(0.00,1.30)
[exit code 0]
```

### 2026-11-27T19:08:31Z — roots of sharedassets1.assets (prefabs)
```
$ python3 /home/claude/work/hier2.py 2>&1 | head -90
648 transforms; 18 roots
root pid=199    'StartHelicopter'                  nodes=6    comps=['?', '?']
root pid=709    'Player'                           nodes=10   comps=['?', '?', '?', '?', '?', '?', '?', '?', '?']
root pid=679    'TrainSound'                       nodes=1    comps=['?', '?', '?']
root pid=680    'HelicopterSound'                  nodes=1    comps=['?', '?', '?']
root pid=813    'Map_Street'                       nodes=147  comps=['?']
root pid=326    'Map_Train'                        nodes=139  comps=['?']
root pid=343    'Map_Town'                         nodes=128  comps=['?']
root pid=434    'Map_Tower'                        nodes=186  comps=['?']
root pid=523    'TruckSound'                       nodes=1    comps=['?', '?', '?']
root pid=808    'Blood'                            nodes=1    comps=['?', '?', '?', '?']
root pid=699    'PlayerAI'                         nodes=4    comps=['?', '?', '?', '?', '?', '?']
root pid=818    'PowerUpItemUI'                    nodes=3    comps=['?', '?']
root pid=534    'MapPlayerUI'                      nodes=2    comps=['?']
root pid=749    'Score'                            nodes=6    comps=['?', '?']
root pid=768    'WinnerText'                       nodes=1    comps=['?', '?', '?', '?', '?', '?', '?']
root pid=329    'CoinAddition'                     nodes=4    comps=['?', '?', '?']
root pid=420    'LogItem'                          nodes=4    comps=['?', '?', '?']
root pid=348    'CamoUpgradeText'                  nodes=4    comps=['?', '?', '?', '?', '?', '?', '?']
[exit code 0]
```

### 2026-11-27T19:08:40Z — level1 Scripts object: MonoBehaviour classes
```
$ python3 /home/claude/work/scripts1.py 2>&1 | head -40
externals of level1:
   1 globalgamemanagers.assets
   2 sharedassets0.assets
   3 sharedassets1.assets
   4 Library/unity default resources
Scripts GO pid 76
Traceback (most recent call last):
  File "/home/claude/work/scripts1.py", line 15, in <module>
    mo=c.component
       ^^^^^^^^^^^
AttributeError: 'PPtr' object has no attribute 'component'
[exit code 0]
```

### 2026-11-27T19:08:44Z — level1 Scripts object: MonoBehaviour classes (fixed)
```
$ python3 /home/claude/work/scripts1.py 2>&1 | head -40
externals of level1:
   1 globalgamemanagers.assets
   2 sharedassets0.assets
   3 sharedassets1.assets
   4 Library/unity default resources
Scripts GO pid 76
  MB pid=520 class=?Expected to read 460 bytes, but only read 32 bytes asm= rawlen=460
  MB pid=521 class=?Expected to read 72 bytes, but only read 32 bytes asm= rawlen=72
  MB pid=522 class=?Expected to read 108 bytes, but only read 32 bytes asm= rawlen=108
  MB pid=523 class=?Expected to read 60 bytes, but only read 32 bytes asm= rawlen=60
  MB pid=524 class=?Expected to read 84 bytes, but only read 32 bytes asm= rawlen=84
[exit code 0]
```

### 2026-11-27T19:08:54Z — resolve MonoBehaviour class names via raw header
```
$ python3 /home/claude/work/scripts2.py 2>&1 | head -20
520 Gamemanager len 460 fields_off 32
521 PowerUpMenu len 72 fields_off 32
522 WeaponStats len 108 fields_off 32
523 PlayerPosUI len 60 fields_off 32
524 SoundManager len 84 fields_off 32
[exit code 0]
```

### 2026-11-27T19:09:01Z — Gamemanager raw field scan (level1 pid 520)
```
$ python3 /home/claude/work/gm.py 2>&1 | head -150
Gamemanager 460
  32: int=0            float=0
  36: PPtr(file=3->sharedassets1.assets, pid=709) = GO:Player
  48: PPtr(file=3->sharedassets1.assets, pid=699) = GO:PlayerAI
  60: int=2            float=2.803e-45
  64: PPtr(file=0->level1, pid=128) = Camera
  76: PPtr(file=0->level1, pid=129) = Camera
  88: PPtr(file=0->level1, pid=97) = GO:Split
 100: int=4            float=5.605e-45
 104: int=0            float=0
 108: PPtr(file=0->level1, pid=81) = GO:PlayerCanvas P2
 120: PPtr(file=0->level1, pid=28) = GO:RoundWinner
 132: PPtr(file=3->sharedassets1.assets, pid=768) = GO:WinnerText
 144: PPtr(file=0->level1, pid=415) = MB:GameoverMenu
 156: int=6            float=8.408e-45
 160: int=1064613045   float=0.9559
 164: int=1064467451   float=0.9472
 168: int=1063315931   float=0.8786
 172: int=1065353216   float=1
 176: int=1064736407   float=0.9632
 180: int=1064309602   float=0.9378
 184: int=1060933958   float=0.7366
 188: int=1065353216   float=1
 192: int=1064497907   float=0.949
 196: int=1063774184   float=0.9059
 200: int=1058050193   float=0.5647
 204: int=1065353216   float=1
 208: int=1063872873   float=0.9118
 212: int=1062338531   float=0.8203
 216: int=1059036362   float=0.6235
 220: int=1065353216   float=1
 224: int=1060295379   float=0.6985
 228: int=1059270176   float=0.6374
 232: int=1057451706   float=0.529
 236: int=1065353216   float=1
 240: int=1055484266   float=0.4559
 244: int=1054429958   float=0.4245
 248: int=1052559864   float=0.3687
 252: int=1065353216   float=1
 256: PPtr(file=0->level1, pid=112) = GO:ReadyUpMenu
 268: PPtr(file=0->level1, pid=26) = GO:Countdown
 280: PPtr(file=0->level1, pid=32) = GO:TopBar
 292: PPtr(file=0->level1, pid=22) = GO:Tie
 304: int=0            float=0
 308: int=4            float=5.605e-45
 312: PPtr(file=3->sharedassets1.assets, pid=343) = GO:Map_Town
 324: PPtr(file=3->sharedassets1.assets, pid=813) = GO:Map_Street
 336: PPtr(file=3->sharedassets1.assets, pid=326) = GO:Map_Train
 348: PPtr(file=3->sharedassets1.assets, pid=434) = GO:Map_Tower
 360: int=6            float=8.408e-45
 364: int=1065353216   float=1
 368: int=1056997505   float=0.502
 372: int=1056997505   float=0.502
 376: int=1065353216   float=1
 380: int=1060352948   float=0.702
 384: int=1065353216   float=1
 388: int=1056997505   float=0.502
 392: int=1065353216   float=1
 396: int=1056997505   float=0.502
 400: int=1059826604   float=0.6706
 404: int=1065353216   float=1
 408: int=1065353216   float=1
 412: int=1065353216   float=1
 416: int=1064761079   float=0.9647
 420: int=1056997505   float=0.502
 424: int=1065353216   float=1
 428: int=1064736407   float=0.9632
 432: int=1061540383   float=0.7727
 436: int=1054684228   float=0.432
 440: int=1065353216   float=1
 444: int=1056997505   float=0.502
 448: int=1065007461   float=0.9794
 452: int=1065353216   float=1
 456: int=1065353216   float=1
[exit code 0]
```

### 2026-11-27T19:09:26Z — look for a usable browser
```
$ which chromium chromium-browser google-chrome firefox node npm 2>&1; node --version; npm --version; ls ~/.cache/ms-playwright 2>&1 | head; pip list 2>/dev/null | grep -iE 'playwright|selenium'
/usr/bin/node
/usr/bin/npm
v22.23.5
10.9.9
ls: cannot access '/root/.cache/ms-playwright': No such file or directory
playwright                 1.63.0
[exit code 0]
```

### 2026-11-27T19:09:27Z — pip: try playwright + chromium download
```
$ pip install playwright --break-system-packages 2>&1 | tail -1; timeout 120 python3 -m playwright install chromium 2>&1 | tail -5
Requirement already satisfied: typing-extensions in /usr/local/lib/python3.12/dist-packages (from pyee<14,>=13->playwright) (4.16.0)
[exit code 0]
```

### 2026-11-27T19:09:55Z — boot ORIGINAL game in headless chromium (baseline)
```
$ python3 /home/claude/work/boot.py http://127.0.0.1:8123/index.html /home/claude/work/shots/orig 40 2>&1 | tail -40
console.log: Bot Browser
BLOCKED https://www.googletagmanager.com/gtag/js?id=G-LE1ZGTPC77
console.error: Failed to load resource: net::ERR_FAILED
console.error: TypeError: Cannot read properties of undefined (reading 'split')
    at http://127.0.0.1:8123/js/v2.313.0/poki-sdk-core-v2.313.0.f.js:5672:50
    at http://127.
console.log: Loading player data from data.unity3d

console.log: Initialize engine version: 2019.3.10f1 (5968d7f82152)

console.log: Creating WebGL 2.0 context.
console.log: Renderer: WebKit WebGL

console.log: Vendor:   WebKit

console.log: Version:  OpenGL ES 3.0 (WebGL 2.0 (OpenGL ES 3.0 Chromium))

console.log: GLES:     3

console.log:  EXT_clip_control GL_EXT_clip_control EXT_color_buffer_float GL_EXT_color_buffer_float EXT_color_buffer_half_float GL_EXT_color_buffer_half_float EXT_conservati
console.log: l_distance WEBGL_compressed_texture_astc GL_WEBGL_compressed_texture_astc WEBGL_compressed_texture_etc GL_WEBGL_compressed_texture_etc WEBGL_compressed_texture_
console.log: OPENGL LOG: Creating OpenGL ES 3.0 graphics device ; Context level  <OpenGL ES 3.0> ; Context handle 18370376

console.log: UnloadTime: 0.399999 ms

console.log: Input Manager initialize...

console.log: --fx-- https://config.uca.cloud.unity3d.com
console.log: [Singleton] An instance of PokiUnitySDK is needed in the scene, so '(singleton) PokiUnitySDK (UnityEngine.GameObject)' was created with DontDestroyOnLoad. 
(Fil
console.log: --fx-- http://po.ki/sitelockredirect
console.error: Failed to load resource: the server responded with a status of 501 (Unsupported method ('POST'))
console.log: --fx-- https://cdp.cloud.unity3d.com/v1/events
console.error: Failed to load resource: the server responded with a status of 501 (Unsupported method ('POST'))
console.log: --fx-- https://cdp.cloud.unity3d.com/v1/events
console.error: Failed to load resource: the server responded with a status of 501 (Unsupported method ('POST'))
console.log: --fx-- https://cdp.cloud.unity3d.com/v1/events
console.error: Failed to load resource: the server responded with a status of 501 (Unsupported method ('POST'))
console.log: --fx-- https://cdp.cloud.unity3d.com/v1/events
console.error: Failed to load resource: the server responded with a status of 501 (Unsupported method ('POST'))
[exit code 0]
```

### 2026-11-27T19:10:53Z — play: click Play on original, screenshots
```
$ python3 /home/claude/work/play.py http://127.0.0.1:8123/index.html /home/claude/work/shots/orig_play 'click:480,455;wait:5;shot;wait:6;shot;wait:8;shot' 2>&1 | tail -3
Call log:
  - navigating to "http://127.0.0.1:8123/index.html", waiting until "load"

[exit code 0]
```

### 2026-11-27T19:11:05Z — play: click Play on original (self-hosting test harness)
```
$ python3 /home/claude/work/play.py /home/claude/work/Getaway-mod /home/claude/work/shots/op 'click:480,455;wait:5;shot;wait:6;shot;wait:8;shot' 2>&1 | tail -3
shots: 3 console lines: 14
[exit code 0]
```

### 2026-11-27T19:12:09Z — dump 4 map prefabs + component stats
```
$ python3 /home/claude/work/prefab_dump.py 2>&1 | cut -c1-600
Street {'SpriteRenderer': 92, 'BoxCollider2D': 48, 'Waypoint': 13, 'PolygonCollider2D': 11, 'Rigidbody2D': 7, 'PowerUpBox': 6, 'Animator': 5, 'Paralax': 4, 'WheelJoint2D': 4, 'ParticleSystem': 3, 'ParticleSystemRenderer': 3, 'StartPlayers': 1, 'WaypointManager': 1, 'PlayAnimation': 1}
Train {'SpriteRenderer': 110, 'BoxCollider2D': 32, 'Animator': 31, 'Waypoint': 5, 'PowerUpBox': 5, 'Paralax': 2, 'SurfaceEffector2D': 2, 'StartPlayers': 1, 'WaypointManager': 1, 'MovingForeground': 1, 'TransportationObj': 1, 'AreaEffector2D': 1, 'AudioSource': 1, 'PolygonCollider2D': 1}
Town {'SpriteRenderer': 78, 'BoxCollider2D': 38, 'Waypoint': 14, 'Rigidbody2D': 7, 'PowerUpBox': 6, 'Animator': 5, 'Paralax': 4, 'AudioSource': 2, 'StartPlayers': 1, 'WaypointManager': 1, 'SortingGroup': 1, 'PlaySound': 1, 'ParticleSystem': 1, 'ParticleSystemRenderer': 1}
Tower {'SpriteRenderer': 115, 'BoxCollider2D': 79, 'Waypoint': 15, 'Animator': 11, 'Rigidbody2D': 10, 'PowerUpBox': 7, 'Paralax': 6, 'AnimationOffset': 5, 'ParticleTrigger': 3, 'AreaEffector2D': 3, 'Elevator': 2, 'TrailRenderer': 2, 'ParticleSystem': 2, 'ParticleSystemRenderer': 2}
[exit code 0]
```

### 2026-11-27T19:13:11Z — decode StartPlayers/WaypointManager/Waypoint/PowerUpBox raw layouts (Map_Town)
```
$ python3 - <<'EOF'
import sys; sys.path.insert(0,'/home/claude/work')
from mbscan import *
for pid in (2347,2268,2326,2280,2260): scan(FN,pid,260)
EOF
== StartPlayers pid=2347 len=128
   32: 3           
   36: PPtr(0,1424) TR:StartSpot
   48: PPtr(0,1226) TR:Mid
   60: PPtr(null)
   72: 0           
   76: 1065353216  1
   80: 1056964608  0.5
   84: 1056964608  0.5
   88: 1065353216  1
   92: 0           
   96: PPtr(0,199) GO:StartHelicopter
  108: -1042808832 -27
  112: -1058013184 -7.5
  116: PPtr(null)
== WaypointManager pid=2268 len=88
   32: 4           
   36: PPtr(null)
   48: PPtr(null)
   60: PPtr(null)
   72: PPtr(null)
   84: 0           
== Waypoint pid=2326 len=92
   32: 1           
   36: 2           
   40: 256         
   44: 2           
   48: PPtr(null)
   60: PPtr(null)
   72: PPtr(null)
   84: 2           
   88: 0           
== Waypoint pid=2280 len=92
   32: 1           
   36: 2           
   40: 256         
   44: 2           
   48: PPtr(null)
   60: PPtr(null)
   72: PPtr(null)
   84: 2           
   88: 0           
== PowerUpBox pid=2260 len=44
   32: PPtr(null)
[exit code 0]
```

### 2026-11-27T19:13:41Z — IL2CPP metadata: field names of gameplay classes
```
$ python3 meta.py Waypoint WaypointManager StartPlayers PowerUpBox Paralax Zipline TransportationObj Elevator MovingForeground ParticleTrigger AnimationOffset PlayAnimation PlaySound Gamemanager 2>/dev/null
Waypoint (typedef 2524): ['spawnable', 'x', 'y', 'bias', 'movingParentObj', 'movingNearbyDist', 'parentDiff', 'waitDir', 'boxSize', 'size', 'offset']
WaypointManager (typedef 2525): ['players', 'curPlayerWaypoints', 'highestPlayerWaypoints', 'distsToEnd', 'waypoints', 'waypointDists', 'totalDist', 'gm']
StartPlayers (typedef 2494): ['path', 'players', 'startDelay', 'playerInterval', 'moveTimeLength', 'playerSpacing', 'exactPlayerStartTime', 'playerPos', 'startTime', 'endDelayTime', 'startObj', 'startPos', 'soundParent', 'gm']
PowerUpBox (typedef 2474): ['overrideItem', 'rotateSpeed', 'respawnTime', 'pu', 'deactive']
Paralax (typedef 2459): ['amount', 'target', 'repeatX', 'playerID', 'bias', 'startPos']
Zipline (typedef 2527): ['catchZone', 'slope', 'pos']
TransportationObj (typedef 2498): ['safeTimeZone', 'movingObj', 'targetPos', 'targetRot', 'moveSpeed', 'rotateLength', 'curRot', 'startRot', 'previousMoveBehavior', 'movingAnimations', 'safeZoneObjs', 'deactivateObjs', 'moving']
Elevator (typedef 2442): ['positions', 'goingUp', 'speed', 'waitAmount', 'startDarkness', 'waitTime']
MovingForeground (typedef 2458): ['moveSpeed', 'repeatX', 'destroyableStartObjs', 'cameraStartSpot', 'firstRepeat', 'startX', 'paralaxes']
ParticleTrigger (typedef 2460): ['particle']
AnimationOffset (typedef 2428): ['speedRange', 'anim']
PlayAnimation (typedef 2461): ['animations', 'startTriggerName', 'stopTriggerName']
PlaySound (typedef 2462): ['playOnEnable']
Gamemanager (typedef 2444): ['curRound', 'testingMap', 'wm', 'firstPlay', 'playerRoundWins', 'totalPlayerRoundWins', 'playerFinshOrder', 'characters', 'playerObj', 'computerObj', 'cameras', 'splitScreenBar', 'finishedPlayers', 'playerTwoCanvas', 'roundWinner', 'winnerText', 'goMenu', 'skinColors', 'readyUpMenu', 'soundStartMenu', 'topBar', 'tieText', 'players', 'maps', 'curMap', 'firstW', 'transport', 'sp', 'movingf', 'playerColors']
[exit code 0]
```

### 2026-11-27T19:13:59Z — Waypoint payload variety across all maps
```
$ python3 wpvar.py
distinct Waypoint payloads: 21 of 47
14 x pid 2253 : 1 2 256 2 0 0 0 0 0 0 0 0 0 2 0
7 x pid 2254 : 0 2 256 2 0 0 0 0 0 0 0 0 0 2 0
4 x pid 2257 : 0 2 0 2 1 0 0 0 0 0 0 0 0 2 0
2 x pid 2277 : 1 2 256 2 1 0 -0.21f 0 0 0 0 0 0 2 0
2 x pid 2293 : 0 2 256 2 1 0 0 0 0 0 0 0 0 2 0
2 x pid 2358 : 1 2 1 2 1 0 -0.12f 0 0 0 0 0 0 2 0
2 x pid 2368 : 1 2 256 2 1 0 -0.12f 0 0 0 0 0 0 2 0
1 x pid 2252 : 0 2 256 2 1 0 -0.12f 0 0 1382 0 100f 1.5f 2 1
1 x pid 2259 : 0 2 256 2 0 0 0 0 0 1234 0 0 0 2 0
1 x pid 2261 : 0 2 256 2 1 0 -1.93f 0 0 0 0 0 0 2 0
1 x pid 2272 : 0 2 1 2 1 0 -0.12f 0 0 0 0 0 0 2 0
1 x pid 2289 : 0 2 256 2 0 0 -0.21f 0 0 0 0 0 0 2 0
[exit code 0]
```

### 2026-11-27T19:14:19Z — catalog all map nodes (sprites, colliders, layers/tags) -> catalog.json
```
$ python3 catalog.py 2>&1 | tail -5
600 rows
tag/layer combos: [((0, 0), 527), ((20002, 0), 24), ((20001, 0), 15), ((0, 8), 12), ((0, 9), 8), ((0, 10), 8), ((2, 0), 4), ((20000, 0), 1), ((20003, 0), 1)]
[exit code 0]
```

### 2026-12-09T09:11:30Z — SMOKE TEST build: verbatim clone of Map_Town as the only map
```
$ python3 smoke.py 2>&1 | tail -12
Traceback (most recent call last):
  File "/home/claude/work/smoke.py", line 4, in <module>
    mp=m.clone_subtree(343)   # Map_Town verbatim
       ^^^^^^^^^^^^^^^^^^^^
  File "/home/claude/work/modlib.py", line 52, in clone_subtree
    b=bytearray(self.objs[rt].data)
      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
TypeError: cannot convert 'NoneType' object to bytearray
[exit code 0]
```

### 2026-12-09T09:11:37Z — SMOKE TEST build (retry)
```
$ python3 smoke.py 2>&1 | tail -12; ls -la site_smoke/Build
clone_subtree 343->2413: 419 objs, 845 PPtr remaps
maps array -> 1 entries
data.unity3d bytes 475654
total 9472
drwxr-xr-x 2 root root    4096 Dec  9 09:11 .
drwxr-xr-x 3 root root    4096 Dec  9 09:11 ..
-rw-r--r-- 1 root root 9689888 Dec  9 09:11 GetawayShootoutPoki.data.unityweb
[exit code 0]
```

### 2026-12-09T09:11:45Z — play SMOKE build
```
$ python3 play.py /home/claude/work/site_smoke shots/smoke 'click:480,455;wait:6;shot;wait:6;shot' 26 2>&1 | tail -3; grep -iE 'exception|error|assert|abort|null' shots/smoke_console.txt | grep -v 'Failed to load resource' | head -8
shots: 2 console lines: 4
error: TypeError: Cannot read properties of undefined (reading 'split')
[exit code 0]
```

### 2026-12-09T09:17:36Z — Experiment C: repack with NO changes
```
$ ./run_variant.sh control

control bytes 465495
shots: 3 console lines: 45
log: Cur round: 0 showing ad: True 
log: Starting a new round! 
[exit code 0]
```

### 2026-12-09T09:18:51Z — Experiment D: clone objects added, maps array untouched
```
$ ./run_variant.sh cloneonly
clone_subtree 343->2413: 419 objs, 845 PPtr remaps
cloneonly bytes 475647
shots: 3 console lines: 45
log: Cur round: 0 showing ad: True 
log: Starting a new round! 
[exit code 0]
```

### 2026-12-09T09:20:04Z — view control gameplay
```
$ echo see shots/control_3.png
see shots/control_3.png
[exit code 0]
```

### 2026-12-09T09:20:10Z — Experiment E: verbatim Town clone (no rename) as the ONLY map
```
$ ./run_variant.sh swap
clone_subtree 343->2413: 419 objs, 845 PPtr remaps
maps array -> 1 entries
swap bytes 475640
shots: 3 console lines: 45
log: Cur round: 0 showing ad: True 
log: Starting a new round! 
[exit code 0]
```

### 2026-12-09T09:23:18Z — export sprite contact sheets
```
$ python3 sheet.py 2>&1 | tail -3
131 used sprite names; 131 exported
sheets: 3
[exit code 0]
```

### 2026-12-09T09:23:37Z — physics components in maps
```
$ python3 phys.py 2>&1 | cut -c1-420 | head -40
Traceback (most recent call last):
  File "/home/claude/work/phys.py", line 14, in <module>
    d=o.read(); print('PhysicsMaterial2D',pid,d.m_Name,'bounce',d.m_Bounciness,'fric',d.m_Friction)
                                                                ^^^^^^^^^^^^^^
AttributeError: 'PhysicsMaterial2D' object has no attribute 'm_Bounciness'. Did you mean: 'bounciness'?
[exit code 0]
```

### 2026-12-09T09:23:40Z — physics components in maps (fixed)
```
$ python3 phys.py 2>&1 | cut -c1-420 | head -40
PhysicsMaterial2D 21 Chair bounce 0.10000000149011612 fric 0.10000000149011612
PhysicsMaterial2D 22 Friction bounce 0.0 fric 1.0
PhysicsMaterial2D 23 Semi-Bouncy bounce 0.30000001192092896 fric 0.10000000149011612
AreaEffector2D 2238 on Force {'m_ColliderMask': BitField(m_Bits=4294967039), 'm_ForceMagnitude': 250.0, 'm_ForceTarget': 0, 'm_ForceVariation': 0.0, 'm_AngularDamping': None, 'm_AngularDrag': 0.0, 'm_Drag': 0.0, 'm_ForceAngle': 225.0, 'm_ForceDirection': None, 'm_LinearDamping': None, 'm_UseColliderMask': True, 'm_UseGlobalAngle': False}
AreaEffector2D 2239 on Force {'m_ColliderMask': BitField(m_Bits=4294967039), 'm_ForceMagnitude': 250.0, 'm_ForceTarget': 0, 'm_ForceVariation': 0.0, 'm_AngularDamping': None, 'm_AngularDrag': 0.0, 'm_Drag': 0.0, 'm_ForceAngle': 225.0, 'm_ForceDirection': None, 'm_LinearDamping': None, 'm_UseColliderMask': True, 'm_UseGlobalAngle': False}
AreaEffector2D 2240 on Force {'m_ColliderMask': BitField(m_Bits=4294967295), 'm_ForceMagnitude': 20.0, 'm_ForceTarget': 0, 'm_ForceVariation': 0.0, 'm_AngularDamping': None, 'm_AngularDrag': 0.0, 'm_Drag': 0.0, 'm_ForceAngle': 90.0, 'm_ForceDirection': None, 'm_LinearDamping': None, 'm_UseColliderMask': True, 'm_UseGlobalAngle': False}
AreaEffector2D 2241 on Force {'m_ColliderMask': BitField(m_Bits=4294967295), 'm_ForceMagnitude': 20.0, 'm_ForceTarget': 0, 'm_ForceVariation': 0.0, 'm_AngularDamping': None, 'm_AngularDrag': 0.0, 'm_Drag': 0.0, 'm_ForceAngle': 90.0, 'm_ForceDirection': None, 'm_LinearDamping': None, 'm_UseColliderMask': True, 'm_UseGlobalAngle': False}
SurfaceEffector2D 2242 on MapTiles_Railway {'m_ColliderMask': BitField(m_Bits=4294967295), 'm_Speed': -18.5, 'm_SpeedVariation': 0.0, 'm_ForceScale': 0.05, 'm_UseBounce': True, 'm_UseColliderMask': True, 'm_UseContactForce': True, 'm_UseFriction': True}
SurfaceEffector2D 2243 on Force {'m_ColliderMask': BitField(m_Bits=4294967295), 'm_Speed': 1.0, 'm_SpeedVariation': 0.0, 'm_ForceScale': 0.1, 'm_UseBounce': True, 'm_UseColliderMask': True, 'm_UseContactForce': False, 'm_UseFriction': True}
collider materials: {('BoxCollider2D', 0, 21): 2, ('BoxCollider2D', 0, 23): 13, ('BoxCollider2D', 5, 30): 4, ('BoxCollider2D', 0, 22): 1}
  box on MapObj_OfficeChairV mat 0 21
  box on MapObj_Box_2 (1) mat 0 23
  box on MapObj_BusSeat mat 0 23
  box on MapObj_Box mat 0 23
  box on Bottom mat 5 30
  box on MapObj_Box (2) mat 0 23
  box on MapObj_BusSeat (5) mat 0 23
  box on MapObj_BusSeat (2) mat 0 23
  box on Bottom mat 5 30
  box on MapTiles_Railway mat 0 22
  box on MapObj_Box (1) mat 0 23
  box on MapObj_BusSeat (3) mat 0 23
  box on MapObj_BusSeat mat 0 23
  box on MapObj_OfficeChairV (1) mat 0 21
  box on MapObj_BusSeat (2) mat 0 23
  box on Back mat 5 30
  box on MapObj_Box_2 mat 0 23
  box on MapObj_BusSeat (5) mat 0 23
  box on MapObj_BusSeat (3) mat 0 23
  box on Back mat 5 30
[exit code 0]
```

### 2026-12-09T09:23:58Z — typetree round-trip safety per class
```
$ python3 rt.py 2>&1 | tail -4
identical: {'PhysicsMaterial2D': 3, 'GameObject': 648, 'Transform': 624, 'Rigidbody2D': 28, 'PolygonCollider2D': 13, 'BoxCollider2D': 200, 'SpriteRenderer': 402, 'AreaEffector2D': 4, 'SurfaceEffector2D': 2}
DIFFERENT: {}
{}
[exit code 0]
```

### 2026-12-09T09:24:24Z — verify edits operate on clone data (not original)
```
$ python3 t_edit.py 2>&1 | tail -6
father {'m_FileID': 0, 'm_PathID': 0} children 30 first child -> 2416 in clone set: True
GO comps in clone set: True Map_Town
renamed: Map_Test comps still clone: True
[exit code 0]
```

### 2026-12-10T07:12:48Z — build_map.py --only-new (test build) -> /home/claude/work/out_test
```
$ time python3 tools/build_map.py --only-new --out /home/claude/work/out_test 2>&1 | tail -15
clone_subtree 343->2413: 419 objects, 845 PPtr remaps
clone_subtree 408->2833: 4 objects, 6 PPtr remaps
clone_subtree 408->2837: 4 objects, 6 PPtr remaps
clone_subtree 832->2842: 4 objects, 6 PPtr remaps
clone_subtree 500->2846: 9 objects, 16 PPtr remaps
clone_subtree 500->2855: 9 objects, 16 PPtr remaps
clone_subtree 408->2864: 4 objects, 6 PPtr remaps
clone_subtree 408->2869: 4 objects, 6 PPtr remaps
Gamemanager.maps: 4 -> 1 entries
wrote /home/claude/work/out_test/GetawayShootoutScrapyard.data.unityweb 9691222 bytes

real	0m1.855s
user	0m1.042s
sys	0m0.071s
[exit code 0]
```

### 2026-12-10T07:12:58Z — play Scrapyard test build (6 screenshots)
```
$ python3 play.py site_new shots/new "$(cat seq_play.txt)" 26 | tail -1; grep -E 'UnityException|NullRef|IndexOutOf|Exception|Starting a new' shots/new_console.txt | cut -c1-200 | head -6
shots: 6 console lines: 53
log: Starting a new round! 
log: Starting a new round! 
[exit code 0]
```

### 2026-12-10T07:14:48Z — debug run A: drop players over the reverse belt (x=-4)
```
$ ./try.sh dbgA '--debug-start -4,-1'
usage: build_map.py [-h] [--only-new] [--debug-start DEBUG_START] [--out OUT]
                    [--belt-speed BELT_SPEED] [--fan-force FAN_FORCE]
                    [--roof-speed ROOF_SPEED] [--pad-bounce PAD_BOUNCE]
build_map.py: error: argument --debug-start: expected one argument
cp: cannot stat 'out_dbgA/GetawayShootoutScrapyard.data.unityweb': No such file or directory
grep: shots/dbgA_console.txt: No such file or directory
[exit code 0]
```

### 2026-12-10T07:14:52Z — debug run A: drop players over the reverse belt (x=-4)
```
$ ./try.sh dbgA '--debug-start=-4,-1'
wrote out_dbgA/GetawayShootoutScrapyard.data.unityweb 9691212 bytes
shots: 6 console lines: 46
[exit code 0]
```

### 2026-12-10T07:16:39Z — tap-drive the human through the new map (no debug start)
```
$ ./try.sh tap '' "$(cat seq_tap.txt)"
wrote out_tap/GetawayShootoutScrapyard.data.unityweb 9691222 bytes
shots: 10 console lines: 67
[exit code 0]
```

### 2026-12-10T07:20:00Z — elimination: hide moved crates/props to find orange pillars
```
$ ./try.sh hide1 '--hide=549,697,764,238,745' "$(cat seq_tap.txt | sed 's/;shot;/;shot;/g')"
wrote out_hide1/GetawayShootoutScrapyard.data.unityweb 9691220 bytes
shots: 10 console lines: 65
[exit code 0]
```

### 2026-12-10T07:22:27Z — TEST: wind shaft relocated to spawn (x=-27); sequence of 8 frames
```
$ ./try.sh shaftT '--shaft-x=-27' "$(cat seq_wait.txt)"
wrote out_shaftT/GetawayShootoutScrapyard.data.unityweb 9691232 bytes
shots: 8 console lines: 45
[exit code 0]
```

### 2026-12-10T07:23:55Z — TEST: wind shaft centred on human spawn (x=-22.1)
```
$ ./try.sh shaftT2 '--shaft-x=-22.1' "$(cat seq_wait.txt)"
wrote out_shaftT2/GetawayShootoutScrapyard.data.unityweb 9691233 bytes
shots: 8 console lines: 45
[exit code 0]
```

### 2026-12-10T07:28:29Z — TEST: shaft force 26 with reference roof slab at y=3
```
$ ./try.sh f26 '--shaft-x=-22.1 --test-roof=-13.4 --fan-force=26' "$(cat seq_fast.txt)"
wrote out_f26/GetawayShootoutScrapyard.data.unityweb 9691162 bytes
shots: 10 console lines: 45
[exit code 0]
```

### 2026-12-10T07:30:04Z — TEST: reverse belt placed at spawn (belt_x=-21)
```
$ ./try.sh beltT '--belt-x=-21 --shaft-x=60' "$(cat seq_f2.txt)"
wrote out_beltT/GetawayShootoutScrapyard.data.unityweb 9691235 bytes
shots: 10 console lines: 44
[exit code 0]
```

### 2026-12-10T07:31:14Z — TEST: trampoline pad under the helicopter drop (-22,-5.25)
```
$ ./try.sh padT '--shaft-x=60 --pad-pos=-22,-5.25' "$(cat seq_f2.txt)"
wrote out_padT/GetawayShootoutScrapyard.data.unityweb 9691231 bytes
shots: 10 console lines: 45
[exit code 0]
```

### 2026-12-10T07:32:45Z — TEST: jump onto trampoline pad (bounce 1.35)
```
$ ./try.sh padJ '--shaft-x=60 --pad-pos=-22,-5.25' "$(cat seq_jump.txt)"
wrote out_padJ/GetawayShootoutScrapyard.data.unityweb 9691231 bytes
shots: 12 console lines: 44
[exit code 0]
```

### 2026-12-10T07:34:05Z — TEST (retry): jump onto trampoline pad, later tap
```
$ ./try.sh padJ2 '--shaft-x=60 --pad-pos=-22,-5.25' "$(cat seq_jump.txt)"
wrote out_padJ2/GetawayShootoutScrapyard.data.unityweb 9691231 bytes
shots: 12 console lines: 44
[exit code 0]
```

### 2026-12-10T07:35:41Z — FINAL 5-map build (defaults)
```
$ python3 tools/build_map.py 2>&1 | tail -12; ls -la Build/ && sha256sum Build/GetawayShootoutPoki.data.unityweb && cat backups/original-build/SHA256SUMS.txt | head -1
clone_subtree 343->2413: 419 objects, 845 PPtr remaps
clone_subtree 408->2833: 4 objects, 6 PPtr remaps
clone_subtree 408->2837: 4 objects, 6 PPtr remaps
clone_subtree 832->2842: 4 objects, 6 PPtr remaps
clone_subtree 500->2846: 9 objects, 16 PPtr remaps
clone_subtree 500->2855: 9 objects, 16 PPtr remaps
clone_subtree 408->2864: 4 objects, 6 PPtr remaps
clone_subtree 408->2869: 4 objects, 6 PPtr remaps
Gamemanager.maps: 4 -> 5 entries
wrote /home/claude/work/Getaway-mod/Build/GetawayShootoutScrapyard.data.unityweb 9691227 bytes
total 33920
drwxr-xr-x  2 root root     4096 Dec 10 07:35 .
drwxr-xr-x 11 root root     4096 Dec 10 07:12 ..
-rw-r--r--  1 root root  9675341 Nov 27 19:07 GetawayShootoutPoki.data.unityweb
-rw-r--r--  1 root root      512 Nov 27 19:07 GetawayShootoutPoki.json
-rw-r--r--  1 root root 14886617 Nov 27 19:07 GetawayShootoutPoki.wasm.code.unityweb
-rw-r--r--  1 root root   453866 Nov 27 19:07 GetawayShootoutPoki.wasm.framework.unityweb
-rw-r--r--  1 root root  9691227 Dec 10 07:35 GetawayShootoutScrapyard.data.unityweb
-rw-r--r--  1 root root      543 Dec 10 07:35 GetawayShootoutScrapyard.json
1045b72d996bc01f8e40b8ff70cf45e51f037287af31e6c97aa72e2c0d95b6d7  Build/GetawayShootoutPoki.data.unityweb
1045b72d996bc01f8e40b8ff70cf45e51f037287af31e6c97aa72e2c0d95b6d7  GetawayShootoutPoki.data.unityweb
[exit code 0]
```

### 2026-12-10T07:35:42Z — data-level verification of the built file
```
$ python3 - <<'EOF'
import sys; sys.path.insert(0,'tools')
import build_map as B, struct
ents=B.read_container('Build/GetawayShootoutScrapyard.data.unityweb'); d3=dict((n.decode(),d) for n,d in ents)['data.unity3d']
m=B.Mod(d3)
gm=m.bf.files['level1'].objects[520]; raw=gm.get_raw_data()
n=struct.unpack_from('<i',raw,308)[0]; print('Gamemanager.maps entries:',n)
for k in range(n):
    fid,pid=struct.unpack_from('<iq',raw,312+12*k); g=m.tt(pid); print('  map',k,'-> sharedassets1 go',pid,g['m_Name'])
# find trampoline & verify material wiring
for pid,o in m.objs.items():
    if o.type.name=='GameObject':
        g=m.tt(pid)
        if g['m_Name'] in('Scrap_Trampoline','Scrap_ReverseBelt','Scrap_RoofExpress','Scrap_WindShaft'):
            info=[]
            for c in m.comp(pid,'BoxCollider2D'):
                t=m.tt(c); mat=t['m_Material']['m_PathID']; info.append(('box',t['m_Size'],'trigger',t['m_IsTrigger'],'effector',t['m_UsedByEffector'],'mat',mat, (m.tt(mat)['m_Name'],round(m.tt(mat)['bounciness'],2)) if mat else None))
            for c in m.comp(pid,'SurfaceEffector2D'): info.append(('speed',m.tt(c)['m_Speed']))
            for c in m.comp(pid,'AreaEffector2D'): info.append(('force',m.tt(c)['m_ForceMagnitude'],m.tt(c)['m_ForceAngle']))
            print(g['m_Name'],'active',g['m_IsActive'],info)
EOF
Gamemanager.maps entries: 5
  map 0 -> sharedassets1 go 343 Map_Town
  map 1 -> sharedassets1 go 813 Map_Street
  map 2 -> sharedassets1 go 326 Map_Train
  map 3 -> sharedassets1 go 434 Map_Tower
  map 4 -> sharedassets1 go 2413 Map_Scrapyard
Scrap_ReverseBelt active True [('box', {'x': 16.0, 'y': 0.6899999976158142}, 'trigger', False, 'effector', True, 'mat', 22, ('Friction', 0.0)), ('speed', -5.0)]
Scrap_WindShaft active True [('box', {'x': 3.0, 'y': 5.5}, 'trigger', True, 'effector', True, 'mat', 0, None), ('force', 28.0, 90.0)]
Scrap_RoofExpress active True [('box', {'x': 11.0, 'y': 0.6899999976158142}, 'trigger', False, 'effector', True, 'mat', 22, ('Friction', 0.0)), ('speed', 8.0)]
Scrap_Trampoline active True [('box', {'x': 5.599999904632568, 'y': 0.5}, 'trigger', False, 'effector', False, 'mat', 2832, ('Trampoline', 1.35))]
[exit code 0]
```
