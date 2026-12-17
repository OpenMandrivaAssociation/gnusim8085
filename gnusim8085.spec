Name:		gnusim8085
Version:	1.4.1
Release:	1
Summary:	Graphical Intel 8085 simulator, assembler and debugger
License:	GPL-2.0-or-later
Group:		Development/Other
URL:		https://github.com/GNUSim8085/GNUSim8085
Source0:	https://github.com/GNUSim8085/GNUSim8085/archive/refs/tags/%{version}.tar.gz#/gnusim8085-%{version}.tar.gz

BuildSystem:	autotools
BuildRequires:	automake
BuildRequires:	gettext
BuildRequires:	pkgconfig(gio-2.0)
BuildRequires:	pkgconfig(gtk+-3.0)
BuildRequires:	pkgconfig(gtksourceview-3.0)
BuildRequires:	/usr/bin/markdown

%description
GNUSim8085 is a graphical simulator, assembler, and debugger for the
Intel 8085 microprocessor. 1.4.1 ports the interface to GTK 3 and adds
an AppStream metainfo file. New translations cover Dutch, Japanese,
Lithuanian, Marathi, Russian, and Thai.

%prep
%autosetup -n GNUSim8085-%{version} -p1
# automake 1.20 dropped these probes. AC_PROG_CC covers them.
sed -i \
	-e '/AM_PROG_CC_STDC/d' \
	-e '/AM_PROG_CC_C_O/d' \
	-e '/AC_HEADER_STDC/d' \
	-e '/AC_ISC_POSIX/d' \
	configure.ac
# Out-of-tree make does not expand a literal glob prerequisite.
sed -i 's/^images = \*\.png/images = $(wildcard $(srcdir)\/*.png)/' doc/help/Makefile.am
sed -i 's|^gnusim8085_example_DATA = examples/\*|gnusim8085_example_DATA = $(wildcard $(srcdir)/examples/*)|' doc/Makefile.am
autoreconf -fi

%install -a
cp README.md ChangeLog COPYING %{buildroot}%{_docdir}/%{name}/

%files -f %{name}.lang
%{_bindir}/gnusim8085
%{_datadir}/%{name}
%{_datadir}/applications/GNUSim8085.desktop
%{_datadir}/metainfo/gnusim8085.appdata.xml
%{_mandir}/man1/gnusim8085.1*
%{_iconsdir}/hicolor/scalable/apps/gnusim8085.svg
%{_docdir}/%{name}
