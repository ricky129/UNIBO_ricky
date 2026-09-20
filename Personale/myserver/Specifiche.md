# LSHW

myserver

description: Computer
width: 64 bits
capabilities: smp vsyscall32
*-core
description: Motherboard
physical id: 0
*-memory
description: System memory
physical id: 0
size: 16GiB
*-cpu
product: Intel(R) Core(TM) i3-9100F CPU @ 3.60GHz
vendor: Intel Corp.
physical id: 1
bus info: cpu@0
version: 6.158.10
size: 4197MHz
capacity: 4200MHz
width: 64 bits
capabilities: fpu fpu_exception wp vme de pse tsc msr pae mce cx8 apic sep mtrr pge mca cmov pat pse36 clflush dts acpi mmx fxsr sse sse2 ss ht tm pbe syscall nx pdpe1gb rdtscp x86-64 constant_tsc art arch_perfmon pebs bts rep_good nopl xtopology nonstop_tsc cpuid aperfmperf pni pclmulqdq dtes64 monitor ds_cpl vmx est tm2 ssse3 sdbg fma cx16 xtpr pdcm pcid sse4_1 sse4_2 x2apic movbe popcnt tsc_deadline_timer aes xsave avx f16c rdrand lahf_lm abm 3dnowprefetch cpuid_fault pti ssbd ibrs ibpb stibp tpr_shadow flexpriority ept vpid ept_ad fsgsbase tsc_adjust bmi1 avx2 smep bmi2 erms invpcid mpx rdseed adx smap clflushopt intel_pt xsaveopt xsavec xgetbv1 xsaves dtherm ida arat pln pts hwp hwp_notify hwp_act_window hwp_epp vnmi md_clear flush_l1d arch_capabilities ibpb_exit_to_user cpufreq
configuration: microcode=250
*-pci
description: Host bridge
product: 8th Gen Core 4-core Desktop Processor Host Bridge/DRAM Registers [Coffee Lake S]
vendor: Intel Corporation
physical id: 100
bus info: pci@0000:00:00.0
version: 07
width: 32 bits
clock: 33MHz
configuration: driver=skl_uncore
resources: irq:0
*-pci:0
description: PCI bridge
product: 6th-10th Gen Core Processor PCIe Controller (x16)
vendor: Intel Corporation
physical id: 1
bus info: pci@0000:00:01.0
version: 07
width: 32 bits
clock: 33MHz
capabilities: pci normal_decode bus_master cap_list
configuration: driver=pcieport
resources: irq:121 ioport:e000(size=4096) memory:f6000000-f70fffff ioport:e0000000(size=301989888)
*-display
description: VGA compatible controller
product: GP107 [GeForce GTX 1050]
vendor: NVIDIA Corporation
physical id: 0
bus info: pci@0000:01:00.0
logical name: /dev/fb0
version: a1
width: 64 bits
clock: 33MHz
capabilities: vga_controller bus_master cap_list rom fb
configuration: depth=32 driver=nvidia latency=0 resolution=1024,768
resources: irq:141 memory:f6000000-f6ffffff memory:e0000000-efffffff memory:f0000000-f1ffffff ioport:e000(size=128) memory:c0000-dffff
*-multimedia
description: Audio device
product: GP107GL High Definition Audio Controller
vendor: NVIDIA Corporation
physical id: 0.1
bus info: pci@0000:01:00.1
logical name: card1
logical name: /dev/snd/controlC1
logical name: /dev/snd/hwC1D0
logical name: /dev/snd/pcmC1D3p
logical name: /dev/snd/pcmC1D7p
logical name: /dev/snd/pcmC1D8p
logical name: /dev/snd/pcmC1D9p
version: a1
width: 32 bits
clock: 33MHz
capabilities: bus_master cap_list
configuration: driver=snd_hda_intel latency=0
resources: irq:17 memory:f7080000-f7083fff
*-input:0
product: HDA NVidia HDMI/DP,pcm=3
physical id: 0
logical name: input21
logical name: /dev/input/event5
*-input:1
product: HDA NVidia HDMI/DP,pcm=7
physical id: 1
logical name: input22
logical name: /dev/input/event6
*-input:2
product: HDA NVidia HDMI/DP,pcm=8
physical id: 2
logical name: input23
logical name: /dev/input/event7
*-input:3
product: HDA NVidia HDMI/DP,pcm=9
physical id: 3
logical name: input24
logical name: /dev/input/event8
*-generic UNCLAIMED
description: System peripheral
product: Xeon E3-1200 v5/v6 / E3-1500 v5 / 6th/7th/8th Gen Core Processor Gaussian Mixture Model
vendor: Intel Corporation
physical id: 8
bus info: pci@0000:00:08.0
version: 00
width: 64 bits
clock: 33MHz
capabilities: cap_list
configuration: latency=0
resources: memory:f724e000-f724efff
*-usb
description: USB controller
product: 200 Series/Z370 Chipset Family USB 3.0 xHCI Controller
vendor: Intel Corporation
physical id: 14
bus info: pci@0000:00:14.0
version: 00
width: 64 bits
clock: 33MHz
capabilities: xhci bus_master cap_list
configuration: driver=xhci_hcd latency=0
resources: irq:129 memory:f7230000-f723ffff
*-communication
description: Communication controller
product: 200 Series PCH CSME HECI #1
vendor: Intel Corporation
physical id: 16
bus info: pci@0000:00:16.0
version: 00
width: 64 bits
clock: 33MHz
capabilities: bus_master cap_list
configuration: driver=mei_me latency=0
resources: irq:142 memory:f724d000-f724dfff
*-raid
description: RAID bus controller
product: SATA Controller [RAID mode]
vendor: Intel Corporation
physical id: 17
bus info: pci@0000:00:17.0
version: 00
width: 32 bits
clock: 66MHz
capabilities: raid bus_master cap_list
configuration: driver=ahci latency=0
resources: irq:134 memory:f7248000-f7249fff memory:f724c000-f724c0ff ioport:f050(size=8) ioport:f040(size=4) ioport:f020(size=32) memory:f724b000-f724b7ff
*-pci:1
description: PCI bridge
product: 200 Series PCH PCI Express Root Port #17
vendor: Intel Corporation
physical id: 1b
bus info: pci@0000:00:1b.0
version: f0
width: 32 bits
clock: 33MHz
capabilities: pci normal_decode bus_master cap_list
configuration: driver=pcieport
resources: irq:122
*-pci:2
description: PCI bridge
product: 200 Series PCH PCI Express Root Port #19
vendor: Intel Corporation
physical id: 1b.2
bus info: pci@0000:00:1b.2
version: f0
width: 32 bits
clock: 33MHz
capabilities: pci normal_decode bus_master cap_list
configuration: driver=pcieport
resources: irq:123
*-pci:3
description: PCI bridge
product: 200 Series PCH PCI Express Root Port #20
vendor: Intel Corporation
physical id: 1b.3
bus info: pci@0000:00:1b.3
version: f0
width: 32 bits
clock: 33MHz
capabilities: pci normal_decode bus_master cap_list
configuration: driver=pcieport
resources: irq:124
*-pci:4
description: PCI bridge
product: 200 Series PCH PCI Express Root Port #21
vendor: Intel Corporation
physical id: 1b.4
bus info: pci@0000:00:1b.4
version: f0
width: 32 bits
clock: 33MHz
capabilities: pci normal_decode bus_master cap_list
configuration: driver=pcieport
resources: irq:125
*-pci:5
description: PCI bridge
product: 200 Series PCH PCI Express Root Port #1
vendor: Intel Corporation
physical id: 1c
bus info: pci@0000:00:1c.0
version: f0
width: 32 bits
clock: 33MHz
capabilities: pci normal_decode bus_master cap_list
configuration: driver=pcieport
resources: irq:126
*-pci:6
description: PCI bridge
product: 200 Series PCH PCI Express Root Port #5
vendor: Intel Corporation
physical id: 1c.4
bus info: pci@0000:00:1c.4
version: f0
width: 32 bits
clock: 33MHz
capabilities: pci normal_decode bus_master cap_list
configuration: driver=pcieport
resources: irq:127
*-pci:7
description: PCI bridge
product: 200 Series PCH PCI Express Root Port #9
vendor: Intel Corporation
physical id: 1d
bus info: pci@0000:00:1d.0
version: f0
width: 32 bits
clock: 33MHz
capabilities: pci normal_decode bus_master cap_list
configuration: driver=pcieport
resources: irq:128 memory:f7100000-f71fffff
*-nvme
description: NVMe device
product: WDC PC SN520 SDAPNUW-256G-1010
vendor: Sandisk Corp
physical id: 0
bus info: pci@0000:08:00.0
logical name: /dev/nvme0
version: 20170000
serial: 201356801417
width: 64 bits
clock: 33MHz
capabilities: nvme nvm_express bus_master cap_list
configuration: driver=nvme latency=0 nqn=nqn.2018-01.com.wdc:nguid:E8238FA6BF53-0001-001B448B467C585C state=live
resources: irq:16 memory:f7100000-f7103fff
*-namespace:0
description: NVMe disk
physical id: 0
logical name: hwmon1
*-namespace:1
description: NVMe disk
physical id: 2
logical name: /dev/ng0n1
*-namespace:2
description: NVMe disk
physical id: 1
bus info: nvme@0:1
logical name: /dev/nvme0n1
configuration: wwid=eui.e8238fa6bf530001001b448b467c585c
*-isa
description: ISA bridge
product: Z370 Chipset LPC/eSPI Controller
vendor: Intel Corporation
physical id: 1f
bus info: pci@0000:00:1f.0
version: 00
width: 32 bits
clock: 33MHz
capabilities: isa bus_master
configuration: latency=0
*-pnp00:00
product: PnP device PNP0c02
physical id: 0
capabilities: pnp
configuration: driver=system
*-pnp00:01
product: PnP device PNP0c02
physical id: 1
capabilities: pnp
configuration: driver=system
*-pnp00:02
product: PnP device PNP0400
physical id: 2
capabilities: pnp
configuration: driver=parport_pc
*-pnp00:03
product: PnP device PNP0501
physical id: 3
capabilities: pnp
configuration: driver=serial
*-pnp00:04
product: PnP device PNP0c02
physical id: 4
capabilities: pnp
configuration: driver=system
*-pnp00:05
product: PnP device PNP0c02
physical id: 5
capabilities: pnp
configuration: driver=system
*-pnp00:06
product: PnP device INT3f0d
vendor: Interphase Corporation
physical id: 6
capabilities: pnp
configuration: driver=system
*-pnp00:07
product: PnP device PNP0c02
physical id: 7
capabilities: pnp
configuration: driver=system
*-pnp00:08
product: PnP device PNP0c02
physical id: 8
capabilities: pnp
configuration: driver=system
*-pnp00:09
product: PnP device PNP0c02
physical id: 9
capabilities: pnp
configuration: driver=system
*-pnp00:0a
product: PnP device PNP0c02
physical id: a
capabilities: pnp
configuration: driver=system
*-memory UNCLAIMED
description: Memory controller
product: 200 Series/Z370 Chipset Family Power Management Controller
vendor: Intel Corporation
physical id: 1f.2
bus info: pci@0000:00:1f.2
version: 00
width: 32 bits
clock: 33MHz (30.3ns)
configuration: latency=0
resources: memory:f7244000-f7247fff
*-multimedia
description: Audio device
product: 200 Series PCH HD Audio
vendor: Intel Corporation
physical id: 1f.3
bus info: pci@0000:00:1f.3
logical name: card0
logical name: /dev/snd/controlC0
logical name: /dev/snd/hwC0D0
logical name: /dev/snd/pcmC0D0c
logical name: /dev/snd/pcmC0D0p
logical name: /dev/snd/pcmC0D1p
logical name: /dev/snd/pcmC0D2c
version: 00
width: 64 bits
clock: 33MHz
capabilities: bus_master cap_list
configuration: driver=snd_hda_intel latency=32
resources: irq:143 memory:f7240000-f7243fff memory:f7220000-f722ffff
*-input:0
product: HDA Intel PCH Rear Mic
physical id: 0
logical name: input25
logical name: /dev/input/event9
*-input:1
product: HDA Intel PCH Front Mic
physical id: 1
logical name: input26
logical name: /dev/input/event10
*-input:2
product: HDA Intel PCH Line
physical id: 2
logical name: input27
logical name: /dev/input/event11
*-input:3
product: HDA Intel PCH Line Out Front
physical id: 3
logical name: input28
logical name: /dev/input/event12
*-input:4
product: HDA Intel PCH Line Out Surround
physical id: 4
logical name: input29
logical name: /dev/input/event13
*-input:5
product: HDA Intel PCH Line Out CLFE
physical id: 5
logical name: input30
logical name: /dev/input/event14
*-input:6
product: HDA Intel PCH Line Out Side
physical id: 6
logical name: input31
logical name: /dev/input/event15
*-input:7
product: HDA Intel PCH Front Headphone
physical id: 7
logical name: input32
logical name: /dev/input/event16
*-serial
description: SMBus
product: 200 Series/Z370 Chipset Family SMBus Controller
vendor: Intel Corporation
physical id: 1f.4
bus info: pci@0000:00:1f.4
version: 00
width: 64 bits
clock: 33MHz
configuration: driver=i801_smbus latency=0
resources: irq:16 memory:f724a000-f724a0ff ioport:f000(size=32)
*-network
description: Ethernet interface
product: Ethernet Connection (2) I219-V
vendor: Intel Corporation
physical id: 1f.6
bus info: pci@0000:00:1f.6
logical name: eno1
version: 00
serial: e0:d5:5e:b0:83:1f
size: 1Gbit/s
capacity: 1Gbit/s
width: 32 bits
clock: 33MHz
capabilities: bus_master cap_list ethernet physical tp 10bt 10bt-fd 100bt 100bt-fd 1000bt-fd autonegotiation
configuration: autonegotiation=on broadcast=yes driver=e1000e driverversion=6.8.0-88-generic duplex=full firmware=0.2-4 latency=0 link=yes multicast=yes port=twisted pair speed=1Gbit/s
resources: irq:135 memory:f7200000-f721ffff
*-scsi
physical id: 1
bus info: scsi@6
logical name: scsi6
capabilities: scsi-host
configuration: driver=usb-storage
*-input:0
product: Sleep Button
physical id: 2
logical name: input0
logical name: /dev/input/event0
capabilities: platform
*-input:1
product: Power Button
physical id: 3
logical name: input1
logical name: /dev/input/event1
capabilities: platform
*-input:2
product: Logitech Wireless Keyboard PID:4023
physical id: 4
logical name: input19
logical name: /dev/input/event3
logical name: input19::capslock
logical name: input19::compose
logical name: input19::kana
logical name: input19::numlock
logical name: input19::scrolllock
capabilities: usb
*-input:3
product: Power Button
physical id: 5
logical name: input2
logical name: /dev/input/event2
capabilities: platform
*-input:4
product: Logitech Wireless Mouse
physical id: 6
logical name: input20
logical name: /dev/input/event4
logical name: /dev/input/mouse0
capabilities: usb

# LSBLK

NAME                           MAJ:MIN RM   SIZE RO TYPE MOUNTPOINTS
loop0                            7:0    0     4K  1 loop /snap/bare/5
loop1                            7:1    0  63.8M  1 loop /snap/core20/2682
loop2                            7:2    0  55.5M  1 loop /snap/core18/2959
loop3                            7:3    0    74M  1 loop /snap/core22/2163
loop4                            7:4    0  73.9M  1 loop /snap/core22/2139
loop5                            7:5    0  66.8M  1 loop /snap/core24/1225
loop6                            7:6    0  55.5M  1 loop /snap/core18/2976
loop7                            7:7    0   516M  1 loop /snap/gnome-42-2204/202
loop8                            7:8    0 250.1M  1 loop /snap/firefox/7355
loop9                            7:9    0  43.7M  1 loop /snap/mission-center/14
loop10                           7:10   0 349.7M  1 loop /snap/gnome-3-38-2004/143
loop11                           7:11   0  91.7M  1 loop /snap/gtk-common-themes/1535
loop12                           7:12   0 151.4M  1 loop /snap/docker/3377
loop13                           7:13   0 250.1M  1 loop /snap/firefox/7298
loop14                           7:14   0 516.2M  1 loop /snap/gnome-42-2204/226
loop15                           7:15   0 164.8M  1 loop /snap/gnome-3-28-1804/198
loop16                           7:16   0 140.6M  1 loop /snap/docker/3265
loop17                           7:17   0  46.7M  1 loop /snap/mission-center/16
loop18                           7:18   0  31.7M  1 loop /snap/nvim/4550
loop19                           7:19   0  31.7M  1 loop /snap/nvim/4538
loop20                           7:20   0  50.9M  1 loop /snap/snapd/25577
loop21                           7:21   0  50.8M  1 loop /snap/snapd/25202
sda                              8:0    0 931.5G  0 disk
└─sda1                           8:1    0 931.5G  0 part
├─raid1vg0-raid1lv0_rmeta_0  252:0    0     4M  0 lvm

│ └─raid1vg0-raid1lv0        252:4    0 931.5G  0 lvm  /mnt/media_drive
└─raid1vg0-raid1lv0_rimage_0 252:1    0 931.5G  0 lvm

└─raid1vg0-raid1lv0        252:4    0 931.5G  0 lvm  /mnt/media_drive
sdb                              8:16   0 931.5G  0 disk
└─sdb1                           8:17   0 931.5G  0 part
├─raid1vg0-raid1lv0_rmeta_1  252:2    0     4M  0 lvm

│ └─raid1vg0-raid1lv0        252:4    0 931.5G  0 lvm  /mnt/media_drive
└─raid1vg0-raid1lv0_rimage_1 252:3    0 931.5G  0 lvm

└─raid1vg0-raid1lv0        252:4    0 931.5G  0 lvm  /mnt/media_drive
sdc                              8:32   0 931.5G  0 disk /mnt/external_backup
nvme0n1                        259:0    0 238.5G  0 disk
├─nvme0n1p1                    259:1    0     1G  0 part /boot/efi
└─nvme0n1p2                    259:2    0 237.4G  0 part /

# LSPCI

00:00.0 Host bridge: Intel Corporation 8th Gen Core 4-core Desktop Processor Host Bridge/DRAM Registers [Coffee Lake S] (rev 07)
00:01.0 PCI bridge: Intel Corporation 6th-10th Gen Core Processor PCIe Controller (x16) (rev 07)
00:08.0 System peripheral: Intel Corporation Xeon E3-1200 v5/v6 / E3-1500 v5 / 6th/7th/8th Gen Core Processor Gaussian Mixture Model
00:14.0 USB controller: Intel Corporation 200 Series/Z370 Chipset Family USB 3.0 xHCI Controller
00:16.0 Communication controller: Intel Corporation 200 Series PCH CSME HECI #1
00:17.0 RAID bus controller: Intel Corporation SATA Controller [RAID mode]
00:1b.0 PCI bridge: Intel Corporation 200 Series PCH PCI Express Root Port #17 (rev f0)
00:1b.2 PCI bridge: Intel Corporation 200 Series PCH PCI Express Root Port #19 (rev f0)
00:1b.3 PCI bridge: Intel Corporation 200 Series PCH PCI Express Root Port #20 (rev f0)
00:1b.4 PCI bridge: Intel Corporation 200 Series PCH PCI Express Root Port #21 (rev f0)
00:1c.0 PCI bridge: Intel Corporation 200 Series PCH PCI Express Root Port #1 (rev f0)
00:1c.4 PCI bridge: Intel Corporation 200 Series PCH PCI Express Root Port #5 (rev f0)
00:1d.0 PCI bridge: Intel Corporation 200 Series PCH PCI Express Root Port #9 (rev f0)
00:1f.0 ISA bridge: Intel Corporation Z370 Chipset LPC/eSPI Controller
00:1f.2 Memory controller: Intel Corporation 200 Series/Z370 Chipset Family Power Management Controller
00:1f.3 Audio device: Intel Corporation 200 Series PCH HD Audio
00:1f.4 SMBus: Intel Corporation 200 Series/Z370 Chipset Family SMBus Controller
00:1f.6 Ethernet controller: Intel Corporation Ethernet Connection (2) I219-V
01:00.0 VGA compatible controller: NVIDIA Corporation GP107 [GeForce GTX 1050] (rev a1)
01:00.1 Audio device: NVIDIA Corporation GP107GL High Definition Audio Controller (rev a1)
08:00.0 Non-Volatile memory controller: Sandisk Corp WD Blue SN500 / PC SN520 x2 M.2 2280 NVMe SSD (rev 01)