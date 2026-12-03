%global debug_package %{nil}

Name:           hyprscreenshot
Version:        %{module_version}
Release:        %{module_release}%{?dist}
Summary:        A hyprtoolkit-based screenshot utility for Wayland compositors
License:        BSD-3-Clause
URL:            https://github.com/hyprwm/hyprscreenshot
Source0:        %{source_tarball}

Provides:       hyprscreenshot = %{version}-%{release}

%description
A simple screenshot utility for Wayland compositors written in hyprtoolkit,
featuring annotations, decorations, notifications, and live OCR preview.

%prep
%autosetup -c

%build
%cmake -DCMAKE_BUILD_TYPE:STRING=Release
%cmake_build

%install
%cmake_install

find %{buildroot} -not -type d | sed "s|%{buildroot}||g" > %{_builddir}/filelist.txt
find %{buildroot}%{_datadir}/hypr* -type d 2>/dev/null | sed "s|%{buildroot}|%dir |g" >> %{_builddir}/filelist.txt || true
sed -i -e 's|\(/share/man/.*\)|\1*|' %{_builddir}/filelist.txt

%files -f %{_builddir}/filelist.txt
%defattr(-,root,root,-)

%changelog
* Thu Dec 03 2026 builder <builder@localhost> - %{version}-%{release}
- Automated build of hyprscreenshot
