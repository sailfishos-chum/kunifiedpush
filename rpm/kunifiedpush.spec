%global     qt6_version 6.8.3
%global     kf6_version 6.3.0
%global     pkgname kopeninghours


%global clientonly 0

Name:       kde-kunifiedpush
#Version:    25.08.2
# Newer versions need openssl >= 3.0.0.
Version:    25.04.3
Release:    1%{?dist}
Summary:    UnifiedPush client library

License:    BSD-2-Clause AND CC0-1.0 AND BSD-3-Clause AND LGPL-2.0-or-later
URL:        https://invent.kde.org/libraries/kunifiedpush
Source0:    %{name}-%{version}.tar.bz2
Patch1:     0001-sailfishos-no-kcm.patch

BuildRequires:  kf6-extra-cmake-modules
BuildRequires:  gcc-c++
BuildRequires:  cmake
BuildRequires:  kf6-rpm-macros
BuildRequires:  desktop-file-utils
# Qt dependencies
BuildRequires:  qt6-qtbase-devel >= %{qt6_version}
BuildRequires:  pkgconfig(Qt6Core)
BuildRequires:  pkgconfig(Qt6Test)
BuildRequires:  pkgconfig(Qt6DBus)
# for the daemon:
BuildRequires:  pkgconfig(Qt6WebSockets)

# KF dependencies
BuildRequires:  kf6-kconfig-devel
BuildRequires:  pkgconfig(KF6CoreAddons) >= %{kf6_version}
BuildRequires:  kf6-ki18n-devel
BuildRequires:  kf6-kservice-devel
BuildRequires:  kf6-solid-devel

# we need openssl/param_build.h
#BuildRequires:  pkgconfig(openssl) >= 3.0.0

%description
%{summary}.

%package devel
Summary:        %{name} development headers
Requires:       %{name}%{?_isa} = %{version}-%{release}

%description devel
The %{name}-devel package contains libraries and header files for
developing applications that use %{name}.

%package distributor
Summary: UnifiedPush distributor daemon
Requires:       %{name}%{?_isa} = %{version}-%{release}
%description distributor
UnifiedPush distributor daemon

%prep
%autosetup -n %{name}-%{version}/upstream -p1

%build
%cmake_kf6 \
        -DKDE_INSTALL_BINDIR:PATH=/usr/bin \
        -DCMAKE_INSTALL_PREFIX:PATH=/usr/ \
        -DKUNIFIEDPUSH_CLIENT_ONLY=FALSE \
        -DBUILD_TESTING=OFF
        %{nil}

%cmake_build

%install
%cmake_install

#%%find_lang kcm_push_notifications

#%%files -f kcm_push_notifications.lang
%files
%license LICENSES/*
#%%doc README.md
%{_kf6_libdir}/libKUnifiedPush.so.*
%{_sysconfdir}/xdg/KDE/kunifiedpush-distributor.conf
%{_kf6_datadir}/qlogging-categories6/org_kde_kunifiedpush.categories

%files devel
%{_kf6_libdir}/libKUnifiedPush.so
%{_includedir}/KUnifiedPush/
%{_kf6_libdir}/cmake/KUnifiedPush/

%files distributor
%{_bindir}/kunifiedpush-distributor
%exclude %{_sysconfdir}/xdg/autostart/org.kde.kunifiedpush-distributor.desktop
%exclude %{_kf6_qtplugindir}/plasma/kcms/systemsettings/kcm_push_notifications.so
%exclude %{_datadir}/locale/*/LC_MESSAGES/kcm_push_notifications.mo
%exclude %{_kf6_datadir}/applications/kcm_push_notifications.desktop
