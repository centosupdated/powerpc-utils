Name:           powerpc-utils
Version:        1.3.4
Release:        10%{?dist}
Summary:        Utilities for PowerPC platforms
Group:          System Environment/Base
License:        GPLv2
URL:            https://github.com/nfont/%{name}/

Source0:        https://github.com/nfont/%{name}/archive/v%{version}.tar.gz
Source1:        nvsetenv

# This hack is needed only for platforms with autoconf < 2.63
Patch0:         powerpc-utils-autoconf.patch
Patch1:         powerpc-utils-1.2.15-man.patch

# add missing man pages: update_flash_nv, pseries_platform
Patch2:         powerpc-utils-1.3.4-update_flash_nv_pseries_platform_man.patch

# bz#1540067 load rpadlpar_io on -C as well
Patch3:         powerpc-utils-1.3.4-load_rpadlpar_io.patch

# bz#1592429 Device nvme0 listed as "Unknown slot type" from lsslot - FW b0502a_1817.920
Patch4:         powerpc-utils-35d01313b5d03069bf8cabbcdfe39944da4ae65c.patch

# bz#1596121, POWER9/P9 ZZ DD2.2 machine frequency varies during workload 
Patch5:         powerpc-utils-149c7022a56e0ffb5fe27681f574d46860323e3c.patch

# bz#1628907, ppc64_cpu tool got aborted while reading frequency
Patch6:         powerpc-utils-fac783d18d61af232b957af259a15ed231f6869b.patch

# bz#1630295, bootlist errors
Patch7:         powerpc-utils-c3f583a9f62ee33080523c2d1d076fdf8d5520e7

# bz#1710217, lparstat and update_flash fixes
Patch8:         powerpc-utils-7fb22cb5.patch
Patch9:         powerpc-utils-081e7ac9.patch
Patch10:        powerpc-utils-7790c5ae.patch
Patch11:        powerpc-utils-d1576f88.patch
Patch12:        powerpc-utils-7be598c7.patch
Patch13:        powerpc-utils-01c9cbcf.patch
Patch14:        powerpc-utils-f567bdb8.patch
Patch15:        powerpc-utils-b5fea40a.patch
Patch16:        powerpc-utils-bc928b06.patch
Patch17:        powerpc-utils-8b7978b1.patch
Patch18:        powerpc-utils-1d414737.patch
# fails getting topology for Broadcom Houston adapter doing DLPAR
Patch19:        powerpc-utils-dd6da6b329bac2743d1c80b5556b494c923c11ad.patch

ExclusiveArch:  ppc64 ppc64le

# This is done before release of F12
Obsoletes:      powerpc-utils-papr < 1.1.6-3
Provides:       powerpc-utils-papr = 1.1.6-3

# should be fixed - libservicelog is not right name
Requires:       libservicelog bc which
Requires:       powerpc-utils-python
Requires:       perl(Data::Dumper)
BuildRequires:  zlib-devel doxygen automake librtas-devel >= 1.4.0 libservicelog-devel >= 1.0.1-2


%description
Utilities for PowerPC platforms.


%prep
%setup -q

# This hack is needed only for platforms with autoconf < 2.63
%if 0%{?fedora} < 9 && 0%{?rhel} < 6
%patch0 -p1 -b .aconf
%endif
%patch1 -p1 -b .man
%patch2 -p1 -b .man1
%patch3 -p1 -b .load_rpadlpar_io
%patch4 -p1 -b .1592429
%patch5 -p1
%patch6 -p1
%patch7 -p1
%patch8 -p1
%patch9 -p1
%patch10 -p1
%patch11 -p1
%patch12 -p1
%patch13 -p1
%patch14 -p1
%patch15 -p1
%patch16 -p1
%patch17 -p1
%patch18 -p1
%patch19 -p1

%build
export CFLAGS="$RPM_OPT_FLAGS -fno-strict-aliasing"
./autogen.sh
%configure
make %{?_smp_mflags}


%install
make install DESTDIR=$RPM_BUILD_ROOT FILES= RCSCRIPTS=
install -m 755 %{SOURCE1} $RPM_BUILD_ROOT%{_sbindir}/nvsetenv

%define pkgdocdir %{_datadir}/doc/%{name}-%{version}
# move doc files
mkdir -p $RPM_BUILD_ROOT%{pkgdocdir}
install $RPM_BUILD_ROOT/usr/share/doc/packages/powerpc-utils/* -t $RPM_BUILD_ROOT%{pkgdocdir}
rm -rf $RPM_BUILD_ROOT/usr/share/doc/packages/powerpc-utils

# remove init script and perl script. They are deprecated
rm -rf $RPM_BUILD_ROOT/etc/init.d/ibmvscsis.sh $RPM_BUILD_ROOT/usr/sbin/vscsisadmin

# nvsetenv is just a wrapper to nvram
ln -s nvram.8.gz $RPM_BUILD_ROOT/%{_mandir}/man8/nvsetenv.8.gz


%files
%{_sbindir}/nvsetenv
%{_sbindir}/nvram
#deprecated, use sosreport instead
%exclude %{_sbindir}/snap
%{_sbindir}/bootlist
%{_sbindir}/ofpathname
%{_sbindir}/ppc64_cpu
%{_sbindir}/lsdevinfo
%{_sbindir}/lsprop
%{_mandir}/man8/nvram.8*
%{_mandir}/man8/nvsetenv.8*
%exclude %{_mandir}/man8/snap.8*
%{_mandir}/man8/bootlist.8*
%{_mandir}/man8/ofpathname.8*

%{_sbindir}/update_flash
%{_sbindir}/activate_firmware
%{_sbindir}/set_poweron_time
%{_sbindir}/rtas_ibm_get_vpd
%{_sbindir}/serv_config
%{_sbindir}/uesensor
%{_sbindir}/hvcsadmin
%{_sbindir}/rtas_dump
%{_sbindir}/rtas_event_decode
%{_sbindir}/sys_ident
%{_sbindir}/drmgr
%{_sbindir}/lsslot
%{_sbindir}/ls-vdev
%{_sbindir}/ls-veth
%{_sbindir}/ls-vscsi
%{_sbindir}/lparstat
%{_sbindir}/pseries_platform
%{_sbindir}/update_flash_nv
%{_sbindir}/errinjct
%{_sbindir}/rtas_dbg

%{_bindir}/amsstat
%{_mandir}/man8/update_flash.8*
%{_mandir}/man8/update_flash_nv.8*
%{_mandir}/man8/activate_firmware.8*
%{_mandir}/man8/set_poweron_time.8*
%{_mandir}/man8/rtas_ibm_get_vpd.8*
%{_mandir}/man8/serv_config.8*
%{_mandir}/man8/uesensor.8*
%{_mandir}/man8/hvcsadmin.8*
%{_mandir}/man8/rtas_dump.8*
%{_mandir}/man8/sys_ident.8*
%{_mandir}/man8/lparstat.8*
%{_mandir}/man5/lparcfg.5*
%{_mandir}/man1/amsstat.1*
%{_mandir}/man8/lsdevinfo.8*
%{_mandir}/man8/rtas_event_decode.8*
%{_mandir}/man8/ls-vdev.8*
%{_mandir}/man8/lsslot.8*
%{_mandir}/man8/lsprop.8*
%{_mandir}/man8/drmgr.8*
%{_mandir}/man8/ls-veth.8*
%{_mandir}/man8/ppc64_cpu.8*
%{_mandir}/man8/ls-vscsi.8*
%{_mandir}/man8/errinjct.8*
%{_mandir}/man8/rtas_dbg.8*
%{_mandir}/man8/pseries_platform.8*

%doc README COPYING Changelog


%changelog
* Tue Jun 04 2019 Than Ngo <than@redhat.com> - 1.3.4-10
- Resolves: #1716888 - fails getting topology for Broadcom Houston adapter doing DLPAR

* Wed May 15 2019 Than Ngo <than@redhat.com> - 1.3.4-9
- Resolves: #1710217 - lparstat and update_flash fixes

* Fri Nov 30 2018 Than Ngo <than@redhat.com> - 1.3.4-8
- Resolves: #1630295, bootlist errors
- Resolves: #1625107, display logical name using bootlist -o option

* Mon Sep 17 2018 Than Ngo <than@redhat.com> - 1.3.4-7
- Resolves: bz#1628907, ppc64_cpu tool got aborted while reading frequency

* Fri Jun 29 2018 Than Ngo <than@redhat.com> - 1.3.4-6
- Resolves: bz#1596121 - POWER9/P9 ZZ DD2.2 machine frequency varies during workload

* Thu Jun 21 2018 Than Ngo <than@redhat.com> - 1.3.4-5
- Resolves: #1592429 - device nvme0 listed as "Unknown slot type" from lsslot"

* Tue Jun 05 2018 Than Ngo <than@redhat.com> - 1.3.4-4
- Resolves: #1540067 - load rpadlpar_io on -C as well

* Fri Sep 15 2017 Than Ngo <than@redhat.com> - 1.3.4-3
- Related: #1478871 - correct bugzilla number in changelog

* Fri Sep 15 2017 Than Ngo <than@redhat.com> - 1.3.4-2
- Related: #1457408 - add missing man pages

* Thu Sep 14 2017 Than Ngo <than@redhat.com> - 1.3.4-1
- Resolves: #1457408 - Update to 1.3.4
- Resolves: #1478871 - "lsslot -c mem" fails with segmentation fault

* Wed Jun 07 2017 Dan Horák <dhorak@redhat.com> - 1.3.3-4
- Resolves: #1459270 - mkvterm calls fail with "DLPAR slot operations are not supported"

* Fri Jun 02 2017 Dan Horák <dhorak@redhat.com> - 1.3.3-3
- Resolves: #1457885 - lsslot doesn't display the slot information

* Tue Mar 21 2017 Sinny Kumari <skumari@redhat.com> - 1.3.3-2
- Related: #1380656 - Rebuild due to soname change in librtas package

* Mon Jan 23 2017 Rafael Fonseca <rdossant@redhat.com> - 1.3.3-1
- Resolves: #1380648 - Update to 1.3.3

* Tue Aug 30 2016 Rafael Fonseca <rdossant@redhat.com> - 1.3.2-2
- Resolves: #1366512 - lparstat segfault if 'SPU' line in /proc/interrupts is
  too long

* Tue Jul 12 2016 Rafael Fonseca <rdossant@redhat.com> - 1.3.2-1
- Resolves: #1355775 - Update 1.3.2 to incorporate various important fixes
- Drop deprecated patches.

* Mon Jul 04 2016 Rafael Fonseca <rdossant@redhat.com> - 1.3.1-2
- Resolves: #1347083 - lparstat doesn't report physc correctly.

* Fri Apr 08 2016 Rafael Fonseca <rdossant@redhat.com> - 1.3.1-1
- Resolves: #1275706 - [7.3 FEAT] powerpc-utils package update - ppc64/ppc64le
- Resolves: #1302728 - [LEGAL] License change in powerpc-utils 1.3.0
- Resolves: #1334203 - Hotplug detach issue with Mellanox CX4 (SR-IOV and
  dedicated)
- Resolves: #1263772 - drmgr command is not giving valid error message under
  RHEL
- Updated upstream URL.
- Drop deprecated patches.

* Tue Sep 08 2015 Jakub Čajka <jcajka@redhat.com> - 1.2.26-2
- Resolves: #1260285 - chhwres command hungs when creating VNIC adapter on RHEL7.1 LE partition (powerpc-utils)

* Thu Jun 25 2015 Jakub Čajka <jcajka@redhat.com> - 1.2.26-1
- Resolves: #1182040 - [7.2 FEAT] powerpc-utils package update - ppc64/ppc64le

* Fri Jun 19 2015 Jakub Čajka <jcajka@redhat.com> - 1.2.25-1
- Resolves: #1182040 - [7.2 FEAT] powerpc-utils package update - ppc64/ppc64le
- Resolves: #1199348 - After migration of RHEL7.1 Little Endian lpar, RMC connection on HMC will be lost (LPM)
- Resolves: #1207823 - drmgr -R flag is not working (powerpc-utils)


* Thu Jan 08 2015 Jakub Čajka <jcajka@redhat.com> - 1.2.24-7
- Related: #1179263 - reverted changes related to this bug

* Tue Jan 06 2015 Jakub Čajka <jcajka@redhat.com> - 1.2.24-6
- Related: #1179263 - fixed file permissions

* Tue Jan 06 2015 Jakub Čajka <jcajka@redhat.com> - 1.2.24-5
- Resolves: #1179263 - RHEL 7.1-LE LPAR: ppc64_cpu --threads-per-core gives wrong data when --smt value set

* Fri Jan 02 2015 Jakub Čajka <jcajka@redhat.com> - 1.2.24-4
- Resolves: #1175812 - powerpc-utils: rtas_dump showing some unwanted character

* Tue Dec 09 2014 Jakub Čajka <jcajka@redhat.com> - 1.2.24-3
- Resolves: #1172087 - snap fails
- snap removed, sosreport should be used instead

* Fri Dec 05 2014 Jakub Čajka <jcajka@redhat.com> - 1.2.24-2
- Resolves: #1170856 - Could not gather LMB information when doing Mem DLPAR on RHEL7.1 Alpha LE (powerpc-utils)

* Thu Nov 27 2014 Jakub Čajka <jcajka@redhat.com> - 1.2.24-1
- Resolves: #1167865 - CPU/Mem DLPAR failed on both RHEL7.1 Alpha BE and LE
- Rebase to 1.2.24

* Fri Nov 14 2014 Jakub Čajka <jcajka@redhat.com> - 1.2.23-2
- Resolves: #1164147 - CVE-2014-4040 powerpc-utils: snap creates archives with fstab and yaboot.conf which may expose certain passwords [rhel-7.1]

* Mon Nov 10 2014 Jakub Čajka <jcajka@redhat.com> - 1.2.23-1
- Resolves: #1161552 - powerpc-utils package update for RHEL7.1 Beta

* Tue Oct 14 2014 Jakub Čajka <jcajka@redhat.com> - 1.2.22-2
- Resolves: #1152313 - STC820:Brazos:JMET:lisafp1:lisap05:RHEL7 Hung/Crashed while running htx ...

* Thu Sep 04 2014 Jakub Čajka <jcajka@redhat.com> - 1.2.22-1
- Related: #1088539 - [7.1 FEAT] powerpc-utils package update - ppc64
- Rebase to 1.2.22

* Mon Aug 25 2014 Jakub Čajka <jcajka@redhat.com> - 1.2.21-1
- Resolves: #1088539 - [7.1 FEAT] powerpc-utils package update - ppc64
- Resolves: #1083221 - Validation Failure with Linux partitions - Inactive RMC ...
- Resolves: #1079246 - powerpc-utils: lsdevinfo does not handle path of device on full system lpar.
- Resolves: #1083791 - powerpc-utils: add support for hotplug of qemu pci virtio devices
- Resolves: #1124006 - powerpc-utils needs ppc64le added to ExclusiveArch

* Wed Mar 12 2014 Karsten Hopp <karsten@redhat.com> 1.2.18-9
- fix parsing of the value supplied for the -s option
- Resolves: #1074629
- fix wrong check of valid_platform() return value
- Resolves: #1074635

* Mon Mar 10 2014 Karsten Hopp <karsten@redhat.com> 1.2.18-8
- update display message when Power System FW entitlement expires
- Resolves: rhbz 1071555

* Mon Feb 17 2014 Jaromir Capik <jcapik@redhat.com> - 1.2.18-7
- drmgr: Fixing addition of device nodes (#1064220)
- sys_ident: Adding support for P8 Systems (#1064484)
- Resolves: rhbz#1064220, rhbz#1064484

* Mon Feb 10 2014 Jaromir Capik <jcapik@redhat.com> - 1.2.18-6
- drmgr: Fixing allocation failures & race when removing adapter (#1061179)
- drmgr: Fixing return code when running with --capabilities (#1061092)
- Fixing bogus date in the changelog
- Cleaning the spec
- Resolves: rhbz#1061179, rhbz#1061092

* Thu Jan 16 2014 Filip Kocina <fkocina@redhat.com> - 1.2.18-5
- Resolves: #1054031 - snap command get hung. No response

* Tue Jan 14 2014 Filip Kocina <fkocina@redhat.com> - 1.2.18-4
- Resolves: #1043455 && #1039473 - nvram tool fails to decompress the data && ofpathname in RHEL7 doesn't handle virtio-blk disks

* Fri Dec 27 2013 Daniel Mach <dmach@redhat.com> - 1.2.18-3
- Mass rebuild 2013-12-27

* Thu Nov 28 2013 Filip Kocina <fkocina@redhat.com> - 1.2.18-2
- Resolves: #1030236 - update FW entitlement message terminology

* Wed Sep 25 2013 Filip Kocina <fkocina@redhat.com> - 1.2.18-1
- Resolves: #1011038 - updated to latest upstream 1.2.18

* Thu Sep 12 2013 Filip Kocina <fkocina@redhat.com> - 1.2.17-1
- Resolves: #947179 - updated to latest upstream 1.2.17 && applying patch nvram

* Wed Jun 26 2013 Tony Breeds <tony@bakeyournoodle.com> - 1.2.16-2
- drmgr: Check for rpadlpar_io module
- resolves: #972606

* Tue May 21 2013 Vasant Hegde <hegdevasant@linux.vnet.ibm.com> - 1.2.16
- Update to latest upstream 1.2.16

* Thu Feb 14 2013 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.15-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_19_Mass_Rebuild

* Wed Jan 16 2013 Karsten Hopp <karsten@redhat.com> 1.2.15-1
- update to 1.2.15
- usysident/usysattn got moved to ppc64-diag package
- multipath ofpathname patch removed as it is upstream now

* Tue Dec 18 2012 Filip Kocina <fkocina@redhat.com> 1.2.14-1
- Resolves: #859222 - updated to latest upstream 1.2.14

* Thu Dec 13 2012 Karsten Hopp <karsten@redhat.com> 1.2.12-4
- Add multipath support to ofpathname for bug #884826

* Tue Sep 04 2012 Karsten Hopp <karsten@redhat.com> 1.2.12-3
- require powerpc-utils-python (#852326 comment 7)

* Sat Jul 21 2012 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.12-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_18_Mass_Rebuild

* Thu Mar 22 2012 Jiri Skala <jskala@redhat.com> - 1.2.12-1
- updated to latest upstream 1.2.12

* Sat Jan 14 2012 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.11-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_17_Mass_Rebuild

* Thu Nov 03 2011 Jiri Skala <jskala@redhat.com> - 1.2.11-2
- updated dependecy

* Mon Oct 31 2011 Jiri Skala <jskala@redhat.com> - 1.2.11-1
- updated to latest upstream 1.2.11
-fixes #749892 - powerpc-utils spec file missing dependency

* Fri Aug 05 2011 Jiri Skala <jskala@redhat.com> - 1.2.10-1
- updated to latest upstream 1.2.10

* Wed Feb 09 2011 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.2.6-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_15_Mass_Rebuild

* Mon Jan 24 2011 Jiri Skala <jskala@redhat.com> - 1.2.6-1
- updated to latest upstream 1.2.6
- removed amsvis man page (amsvis moved to powerpc-utils-python)
- added lparcfg man page - doc to /proc/ppc64/lparcfg

* Thu Jun 24 2010 Roman Rakus <rrakus@redhat.com> - 1.2.2-14
- Compile with -fno-strict-aliasing CFLAG
- linked nvsetenv man page to nvram man page
- Updated man page of ofpathname
- Updated amsstat script

* Tue Jun 15 2010 Roman Rakus <rrakus@redhat.com> - 1.2.2-11
- Correct the parameter handling of ppc64_cpu when setting the run-mode

* Wed Jun 09 2010 Roman Rakus <rrakus@redhat.com> - 1.2.2-10
- Added some upstream patches
- also bump release

* Wed Jun 02 2010 Roman Rakus <rrakus@redhat.com> - 1.2.2-4
- correct the parameter checking when attempting to set the run mode
- also bump release

* Fri Mar 05 2010 Roman Rakus <rrakus@redhat.com> - 1.2.2-2
- Removed deprecated init script and perl script

* Thu Oct 29 2009 Stepan Kasal <skasal@redhat.com> - 1.2.2-1
- new upstream version
- amsvis removed, this package has no longer anything with python
- change the manual pages in the file list so that it does not depend on
  particular compression used
- add patch for configure.ac on platforms with autoconf < 2.63
- use standard %%configure/make in %%build

* Mon Aug 17 2009 Roman Rakus <rrakus@redhat.com> - 1.2.0-1
- Bump tu version 1.2.0 - powerpc-utils and powerpc-utils-papr get merged

* Sun Jul 26 2009 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.1.3-3
- Rebuilt for https://fedoraproject.org/wiki/Fedora_12_Mass_Rebuild

* Mon Apr 06 2009 Roman Rakus <rrakus@redhat.com> - 1.1.3-1
- new upstream version 1.1.3

* Tue Mar 03 2009 Roman Rakus <rrakus@redhat.com> - 1.1.2-1
- new upstream version 1.1.2

* Thu Feb 26 2009 Fedora Release Engineering <rel-eng@lists.fedoraproject.org> - 1.1.1-2
- Rebuilt for https://fedoraproject.org/wiki/Fedora_11_Mass_Rebuild

* Thu Feb 19 2009 Roman Rakus <rrakus@redhat.com> - 1.1.1-1
- new upstream version 1.1.1

* Mon Feb 18 2008 Fedora Release Engineering <rel-eng@fedoraproject.org> - 1.0.6-3
- Autorebuild for GCC 4.3

* Mon Dec  3 2007 David Woodhouse <dwmw2@redhat.com> 1.0.6-2
- Add --version to nvsetenv, for ybin compatibility

* Fri Nov 23 2007 David Woodhouse <dwmw2@redhat.com> 1.0.6-1
- New package, split from ppc64-utils
