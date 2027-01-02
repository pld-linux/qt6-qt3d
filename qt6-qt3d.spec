# Note on packaging .cmake files for plugins:
# Base Qt6${component}Config.cmake file includes all existing Qt6${component}_*Plugin.cmake
# files, which trigger check for presence of plugin module in filesystem.
# Thus, for plugins separated into subpackages, we package plugins .cmake file
# together with module, and the rest of .cmake files in appropriate -devel subpackage.
#
# Conditional build:
# -- build targets
%bcond_without	doc				# Documentation
# -- features
%bcond_without	pch				# pch (pre-compiled headers) in qmake
# -- build system
%bcond_with	samurai				# use ninja instead of samurai

# cmake autogen (moc/uic/rcc) spawns many threads per job; on high-core
# machines this exhausts RLIMIT_NPROC and aborts the build. Cap to 16.
%define		_smp_ncpus_max	16

Summary:	The Qt6 3D libraries
Summary(pl.UTF-8):	Biblioteki Qt6 3D
Name:		qt6-qt3d
Version:	6.12.1
Release:	0.1
License:	LGPL v3 or GPL v2 or GPL v3 or commercial
Group:		X11/Libraries
Source0:	https://download.qt.io/official_releases/qt/6.12/%{version}/submodules/qt3d-everywhere-src-%{version}.tar.xz
# Source0-md5:	a43ea63109dc25df80da770f74de128e
URL:		https://www.qt.io/
BuildRequires:	EGL-devel
BuildRequires:	GConf2-devel
BuildRequires:	OpenGL-devel
BuildRequires:	Vulkan-Loader-devel
BuildRequires:	alsa-lib-devel
BuildRequires:	assimp-devel >= 5
BuildRequires:	at-spi2-core-devel
BuildRequires:	bluez-libs-devel
# qdoc
BuildRequires:	clang-devel
BuildRequires:	cmake >= 3.22
BuildRequires:	dbus-devel >= 1.2
BuildRequires:	double-conversion-devel
BuildRequires:	ffmpeg-devel
BuildRequires:	flite-devel
BuildRequires:	fontconfig-devel
BuildRequires:	freetype-devel >= 2.2.0
BuildRequires:	gdb
BuildRequires:	glib2-devel >= 1:2.32.0
BuildRequires:	grpc-devel
BuildRequires:	gstreamer-devel >= 1.0
BuildRequires:	gstreamer-gl-devel >= 1.0
BuildRequires:	gstreamer-plugins-bad-devel >= 1.0
BuildRequires:	gstreamer-plugins-base-devel >= 1.0
BuildRequires:	gypsy-devel
BuildRequires:	harfbuzz-devel >= 4.3.0
BuildRequires:	harfbuzz-subset-devel >= 4.3.0
BuildRequires:	hunspell-devel
BuildRequires:	jasper-devel
BuildRequires:	lcms2-devel
BuildRequires:	libb2-devel
BuildRequires:	libjpeg-devel
BuildRequires:	libmng-devel
BuildRequires:	libpng-devel >= 2:1.6.0
BuildRequires:	libstdc++-devel >= 6:10
BuildRequires:	liburing-devel
BuildRequires:	libva-devel
BuildRequires:	libwebp-devel
BuildRequires:	libxcb-devel >= 1.12
BuildRequires:	libxml2-devel
BuildRequires:	minizip-devel
BuildRequires:	mtdev-devel
%{!?with_samurai:BuildRequires:	ninja >= 1.7.2}
BuildRequires:	openssl-devel >= 1.1.1
BuildRequires:	opus-devel >= 1.3.1
BuildRequires:	pciutils-devel
BuildRequires:	pcre2-16-devel >= 10.20
BuildRequires:	pcsc-lite-devel
BuildRequires:	pipewire-devel >= 0.3
BuildRequires:	pkgconfig
BuildRequires:	poppler-cpp-devel
BuildRequires:	protobuf-c-devel
BuildRequires:	protobuf-devel
BuildRequires:	pulseaudio-devel
BuildRequires:	python3 >= 1:3.8
BuildRequires:	python3-devel-tools
BuildRequires:	python3-html5lib
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	re2-devel >=  20230601
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpmbuild(macros) >= 2.047
%{?with_samurai:BuildRequires:	samurai}
BuildRequires:	sed >= 4.0
BuildRequires:	snappy-devel
BuildRequires:	speech-dispatcher-devel
BuildRequires:	tar >= 1:1.22
BuildRequires:	udev-devel
BuildRequires:	wayland-devel >= 1.15
BuildRequires:	xcb-util-cursor-devel >= 0.1.1
BuildRequires:	xcb-util-devel >= 0.1.1
BuildRequires:	xcb-util-image-devel >= 0.3.9
BuildRequires:	xcb-util-keysyms-devel >= 0.3.9
BuildRequires:	xcb-util-renderutil-devel >= 0.3.9
BuildRequires:	xcb-util-wm-devel >= 0.3.9
BuildRequires:	xorg-lib-libICE-devel
BuildRequires:	xorg-lib-libSM-devel
BuildRequires:	xorg-lib-libX11-devel
BuildRequires:	xorg-lib-libXcursor-devel
BuildRequires:	xorg-lib-libXext-devel
BuildRequires:	xorg-lib-libXfixes-devel
BuildRequires:	xorg-lib-libXi-devel
BuildRequires:	xorg-lib-libXinerama-devel
BuildRequires:	xorg-lib-libXrandr-devel
BuildRequires:	xorg-lib-libXrender-devel >= 0.6
BuildRequires:	xorg-lib-libxkbcommon-devel >= 0.9.0
BuildRequires:	xorg-lib-libxkbcommon-x11-devel >= 0.9.0
BuildRequires:	xz
BuildRequires:	zlib-devel >= 1.0.8
BuildRequires:	zstd-devel >= 1.3
BuildRequires:	Qt6Concurrent-devel = %{version}
BuildRequires:	Qt6Core-devel = %{version}
# No Qt6 implementation.
# BuildRequires:	Qt6Gamepad-devel = %{version}
BuildRequires:	Qt6Gui-devel = %{version}
BuildRequires:	Qt6Multimedia-devel = %{version}
BuildRequires:	Qt6Network-devel = %{version}
BuildRequires:	Qt6OpenGL-devel = %{version}
BuildRequires:	Qt6Qml-devel = %{version}
BuildRequires:	Qt6Quick-devel = %{version}
BuildRequires:	Qt6ShaderTools-devel = %{version}
BuildRequires:	Qt6Widgets-devel = %{version}
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%define		filterout	-flto

%define		qt6dir		%{_libdir}/qt6

%description
Qt6 3D libraries.

%description -l pl.UTF-8
Biblioteki Qt6 3D.

%package -n Qt63D
Summary:	The Qt6 3D libraries
Summary(pl.UTF-8):	Biblioteki Qt6 3D
Group:		X11/Libraries
Requires:	Qt6Core = %{version}
Requires:	Qt6Gui = %{version}
Requires:	assimp >= 5

%description -n Qt63D
Qt6 3D libraries.

%description -n Qt63D -l pl.UTF-8
Biblioteki Qt6 3D.

%package -n Qt63D-devel
Summary:	Qt6 3D - development files
Summary(pl.UTF-8):	Biblioteki Qt6 3D - pliki programistyczne
Group:		X11/Development/Libraries
Requires:	Qt63D = %{version}
Requires:	Qt6Concurrent-devel = %{version}
Requires:	Qt6Core-devel = %{version}
Requires:	Qt6Gui-devel = %{version}
Requires:	Qt6Qml-devel = %{version}

%description -n Qt63D-devel
Qt6 3D - development files.

%description -n Qt63D-devel -l pl.UTF-8
Biblioteki Qt6 3D - pliki programistyczne.

%package -n Qt63D-doc
Summary:	Qt6 3D documentation in HTML format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 3D w formacie HTML
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt63D-doc
Qt6 3D documentation in HTML format.

%description -n Qt63D-doc -l pl.UTF-8
Dokumentacja do biblioteki Qt6 3D w formacie HTML.

%package -n Qt63D-doc-qch
Summary:	Qt6 3D documentation in QCH format
Summary(pl.UTF-8):	Dokumentacja do biblioteki Qt6 3D w formacie QCH
Group:		Documentation
Requires:	qt6-doc-common = %{version}
BuildArch:	noarch

%description -n Qt63D-doc-qch
Qt6 3D documentation in QCH format.

%description -n Qt63D-doc-qch -l pl.UTF-8
Dokumentacja do biblioteki Qt6 3D w formacie QCH.

%package -n Qt63D-examples
Summary:	Examples for Qt6 3D library
Summary(pl.UTF-8):	Przykłady do biblioteki Qt6 3D
Group:		X11/Development/Libraries
BuildArch:	noarch

%description -n Qt63D-examples
Examples for Qt6 3D library.

%description -n Qt63D-examples -l pl.UTF-8
Przykłady do biblioteki Qt6 3D.

%prep
%setup -q -n qt3d-everywhere-src-%{version}

%build
# Make sure arg-less sub-invocations will follow our parallel build setting
export CMAKE_BUILD_PARALLEL_LEVEL="%__jobs"
%{?with_samurai:export SAMUFLAGS="%{_smp_mflags}"}
export VERBOSE=1
export CFLAGS="%{rpmcflags}"
export CXXFLAGS="%{rpmcxxflags}"
export LDFLAGS="%{rpmldflags}"

%cmake -B build \
	-GNinja \
	-DBUILD_SHARED_LIBS=ON \
	-DBUILD_WITH_PCH=%{__ON_OFF pch} \
	%{?with_samurai:-DCMAKE_MAKE_PROGRAM:FILEPATH=/usr/bin/samu} \
	-DCMAKE_INSTALL_PREFIX=%{_prefix} \
	-DINSTALL_ARCHDATADIR=%{qt6dir} \
	-DINSTALL_BINDIR=%{qt6dir}/bin \
	-DINSTALL_LIBDIR=%{_libdir} \
	-DINSTALL_LIBEXECDIR=%{qt6dir}/libexec \
	-DINSTALL_DATADIR=%{_datadir}/qt6 \
	-DINSTALL_DOCDIR=%{_docdir}/qt6-doc \
	-DINSTALL_INCLUDEDIR=%{_includedir}/qt6 \
	-DINSTALL_EXAMPLESDIR=%{_examplesdir}/qt6 \
	-DINSTALL_MKSPECSDIR=%{qt6dir}/mkspecs \
	-DINSTALL_PLUGINSDIR=%{qt6dir}/plugins \
	-DINSTALL_QMLDIR=%{qt6dir}/qml \
	-DINSTALL_SYSCONFDIR=%{_sysconfdir}/qt6 \
	-DINSTALL_TRANSLATIONSDIR=%{_datadir}/qt6/translations \
	%{?with_samurai:-DNinja_EXECUTABLE:FILEPATH=/usr/bin/samu} \
	-DQT_BUILD_EXAMPLES=OFF \
	-DQT_DISABLE_RPATH=TRUE \
	-DQT_NO_FEATURE_AUTO_RESET=ON \
	-DQT_GENERATE_SBOM:BOOL=OFF \
	-DQT_FEATURE_system_zlib=ON

%{__cmake} --build build --verbose %{_smp_mflags}

%if %{with doc}
%{__cmake} --build build --target docs --verbose %{_smp_mflags}
%endif

%install
rm -rf $RPM_BUILD_ROOT
install -d $RPM_BUILD_ROOT{%{_sysconfdir}/qt6,%{_bindir},%{_pkgconfigdir},%{qt6dir}/libexec}

DESTDIR=$RPM_BUILD_ROOT %{__cmake} --install build/

%if %{with doc}
DESTDIR=$RPM_BUILD_ROOT %{__cmake} --build build/ --target install_docs
%endif

# kill unnecessary -L%{_libdir} from *.prl, *.pc
%{__sed} -i -e "s,-L%{_libdir} \?,,g" \
	$RPM_BUILD_ROOT%{_libdir}/*.prl \
	$RPM_BUILD_ROOT%{_pkgconfigdir}/*.pc

mkdir -p $RPM_BUILD_ROOT%{_examplesdir}/%{name}
cp -a examples/* $RPM_BUILD_ROOT%{_examplesdir}/%{name}

%clean
rm -rf $RPM_BUILD_ROOT

%post	-n Qt63D -p /sbin/ldconfig
%postun	-n Qt63D -p /sbin/ldconfig

%files -n Qt63D
%defattr(644,root,root,755)
%{_libdir}/libQt63DAnimation.so.*.*.*
%ghost %{_libdir}/libQt63DAnimation.so.6
%{_libdir}/libQt63DCore.so.*.*.*
%ghost %{_libdir}/libQt63DCore.so.6
%{_libdir}/libQt63DExtras.so.*.*.*
%ghost %{_libdir}/libQt63DExtras.so.6
%{_libdir}/libQt63DInput.so.*.*.*
%ghost %{_libdir}/libQt63DInput.so.6
%{_libdir}/libQt63DLogic.so.*.*.*
%ghost %{_libdir}/libQt63DLogic.so.6
%{_libdir}/libQt63DQuick.so.*.*.*
%ghost %{_libdir}/libQt63DQuick.so.6
%{_libdir}/libQt63DQuickAnimation.so.*.*.*
%ghost %{_libdir}/libQt63DQuickAnimation.so.6
%{_libdir}/libQt63DQuickExtras.so.*.*.*
%ghost %{_libdir}/libQt63DQuickExtras.so.6
%{_libdir}/libQt63DQuickInput.so.*.*.*
%ghost %{_libdir}/libQt63DQuickInput.so.6
%{_libdir}/libQt63DQuickLogic.so.*.*.*
%ghost %{_libdir}/libQt63DQuickLogic.so.6
%{_libdir}/libQt63DQuickRender.so.*.*.*
%ghost %{_libdir}/libQt63DQuickRender.so.6
%{_libdir}/libQt63DQuickScene2D.so.*.*.*
%ghost %{_libdir}/libQt63DQuickScene2D.so.6
%{_libdir}/libQt63DQuickScene3D.so.*.*.*
%ghost %{_libdir}/libQt63DQuickScene3D.so.6
%{_libdir}/libQt63DRender.so.*.*.*
%ghost %{_libdir}/libQt63DRender.so.6
# - loaded from src/render/geometry/qmesh.cpp
%dir %{qt6dir}/plugins/geometryloaders
%{_libdir}/qt6/plugins/geometryloaders/libdefaultgeometryloader.so
%{_libdir}/qt6/plugins/geometryloaders/libgltfgeometryloader.so
# - loaded from src/render/qrendererpluginfactory.cpp
%dir %{qt6dir}/plugins/renderers
%{qt6dir}/plugins/renderers/libopenglrenderer.so
%{qt6dir}/plugins/renderers/librhirenderer.so
# - loaded from src/render/frontend/qrenderpluginfactory.cpp
%dir %{qt6dir}/plugins/renderplugins
%{_libdir}/qt6/plugins/renderplugins/libscene2d.so
# - loaded from src/render/io/qsceneimportfactory.cpp
%dir %{qt6dir}/plugins/sceneparsers
%{_libdir}/qt6/plugins/sceneparsers/libassimpsceneimport.so
%{_libdir}/qt6/plugins/sceneparsers/libgltfsceneexport.so
%{_libdir}/qt6/plugins/sceneparsers/libgltfsceneimport.so
%dir %{qt6dir}/qml/Qt3D
%dir %{qt6dir}/qml/Qt3D/Animation
%{qt6dir}/qml/Qt3D/Animation/libquick3danimationplugin.so
%{qt6dir}/qml/Qt3D/Animation/plugins.qmltypes
%{qt6dir}/qml/Qt3D/Animation/qmldir
%dir %{qt6dir}/qml/Qt3D/Core
%{qt6dir}/qml/Qt3D/Core/libquick3dcoreplugin.so
%{qt6dir}/qml/Qt3D/Core/plugins.qmltypes
%{qt6dir}/qml/Qt3D/Core/qmldir
%dir %{qt6dir}/qml/Qt3D/Extras
%{qt6dir}/qml/Qt3D/Extras/libquick3dextrasplugin.so
%{qt6dir}/qml/Qt3D/Extras/plugins.qmltypes
%{qt6dir}/qml/Qt3D/Extras/qmldir
%dir %{qt6dir}/qml/Qt3D/Input
%{qt6dir}/qml/Qt3D/Input/libquick3dinputplugin.so
%{qt6dir}/qml/Qt3D/Input/plugins.qmltypes
%{qt6dir}/qml/Qt3D/Input/qmldir
%dir %{qt6dir}/qml/Qt3D/Logic
%{qt6dir}/qml/Qt3D/Logic/libquick3dlogicplugin.so
%{qt6dir}/qml/Qt3D/Logic/plugins.qmltypes
%{qt6dir}/qml/Qt3D/Logic/qmldir
%dir %{qt6dir}/qml/Qt3D/Render
%{qt6dir}/qml/Qt3D/Render/libquick3drenderplugin.so
%{qt6dir}/qml/Qt3D/Render/plugins.qmltypes
%{qt6dir}/qml/Qt3D/Render/qmldir
%dir %{qt6dir}/qml/QtQuick/Scene2D
%{qt6dir}/qml/QtQuick/Scene2D/libqtquickscene2dplugin.so
%{qt6dir}/qml/QtQuick/Scene2D/plugins.qmltypes
%{qt6dir}/qml/QtQuick/Scene2D/qmldir
%dir %{qt6dir}/qml/QtQuick/Scene3D
%{qt6dir}/qml/QtQuick/Scene3D/libqtquickscene3dplugin.so
%{qt6dir}/qml/QtQuick/Scene3D/plugins.qmltypes
%{qt6dir}/qml/QtQuick/Scene3D/qmldir

%files -n Qt63D-devel
%defattr(644,root,root,755)
%{_libdir}/libQt63DAnimation.so
%{_libdir}/libQt63DCore.so
%{_libdir}/libQt63DExtras.so
%{_libdir}/libQt63DInput.so
%{_libdir}/libQt63DLogic.so
%{_libdir}/libQt63DQuickAnimation.so
%{_libdir}/libQt63DQuickExtras.so
%{_libdir}/libQt63DQuickInput.so
%{_libdir}/libQt63DQuickLogic.so
%{_libdir}/libQt63DQuickRender.so
%{_libdir}/libQt63DQuickScene2D.so
%{_libdir}/libQt63DQuickScene3D.so
%{_libdir}/libQt63DQuick.so
%{_libdir}/libQt63DRender.so
%{_libdir}/libQt63DAnimation.prl
%{_libdir}/libQt63DCore.prl
%{_libdir}/libQt63DExtras.prl
%{_libdir}/libQt63DInput.prl
%{_libdir}/libQt63DLogic.prl
%{_libdir}/libQt63DQuickAnimation.prl
%{_libdir}/libQt63DQuickExtras.prl
%{_libdir}/libQt63DQuickInput.prl
%{_libdir}/libQt63DQuickLogic.prl
%{_libdir}/libQt63DQuick.prl
%{_libdir}/libQt63DQuickRender.prl
%{_libdir}/libQt63DQuickScene2D.prl
%{_libdir}/libQt63DQuickScene3D.prl
%{_libdir}/libQt63DRender.prl
%{_includedir}/qt6/Qt3DAnimation
%{_includedir}/qt6/Qt3DCore
%{_includedir}/qt6/Qt3DExtras
%{_includedir}/qt6/Qt3DInput
%{_includedir}/qt6/Qt3DLogic
%{_includedir}/qt6/Qt3DQuick
%{_includedir}/qt6/Qt3DQuickAnimation
%{_includedir}/qt6/Qt3DQuickExtras
%{_includedir}/qt6/Qt3DQuickInput
%{_includedir}/qt6/Qt3DQuickLogic
%{_includedir}/qt6/Qt3DQuickRender
%{_includedir}/qt6/Qt3DQuickScene2D
%{_includedir}/qt6/Qt3DQuickScene3D
%{_includedir}/qt6/Qt3DRender
%{_pkgconfigdir}/Qt63DAnimation.pc
%{_pkgconfigdir}/Qt63DCore.pc
%{_pkgconfigdir}/Qt63DExtras.pc
%{_pkgconfigdir}/Qt63DInput.pc
%{_pkgconfigdir}/Qt63DLogic.pc
%{_pkgconfigdir}/Qt63DQuickAnimation.pc
%{_pkgconfigdir}/Qt63DQuickExtras.pc
%{_pkgconfigdir}/Qt63DQuickInput.pc
%{_pkgconfigdir}/Qt63DQuickLogic.pc
%{_pkgconfigdir}/Qt63DQuick.pc
%{_pkgconfigdir}/Qt63DQuickRender.pc
%{_pkgconfigdir}/Qt63DQuickScene2D.pc
%{_pkgconfigdir}/Qt63DQuickScene3D.pc
%{_pkgconfigdir}/Qt63DRender.pc
%{_libdir}/cmake/Qt6BuildInternals/StandaloneTests/Qt3DTestsConfig.cmake
%{_libdir}/cmake/Qt63DAnimation
%{_libdir}/cmake/Qt63DAnimationPrivate
%{_libdir}/cmake/Qt63DCore
%{_libdir}/cmake/Qt63DCorePrivate
%{_libdir}/cmake/Qt63DExtras
%{_libdir}/cmake/Qt63DExtrasPrivate
%{_libdir}/cmake/Qt63DInput
%{_libdir}/cmake/Qt63DInputPrivate
%{_libdir}/cmake/Qt63DLogic
%{_libdir}/cmake/Qt63DLogicPrivate
%{_libdir}/cmake/Qt63DQuick
%{_libdir}/cmake/Qt63DQuickPrivate
%{_libdir}/cmake/Qt63DQuickAnimation
%{_libdir}/cmake/Qt63DQuickAnimationPrivate
%{_libdir}/cmake/Qt63DQuickExtras
%{_libdir}/cmake/Qt63DQuickExtrasPrivate
%{_libdir}/cmake/Qt63DQuickInput
%{_libdir}/cmake/Qt63DQuickInputPrivate
%{_libdir}/cmake/Qt63DQuickLogic
%{_libdir}/cmake/Qt63DQuickLogicPrivate
%{_libdir}/cmake/Qt63DQuickRender
%{_libdir}/cmake/Qt63DQuickRenderPrivate
%{_libdir}/cmake/Qt63DQuickScene2D
%{_libdir}/cmake/Qt63DQuickScene2DPrivate
%{_libdir}/cmake/Qt63DQuickScene3D
%{_libdir}/cmake/Qt63DQuickScene3DPrivate
%{_libdir}/cmake/Qt63DRender
%{_libdir}/cmake/Qt63DRenderPrivate
%{_libdir}/cmake/Qt6/FindWrapQt3DAssimp.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6qtquickscene2dplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6qtquickscene3dplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6quick3danimationplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6quick3dcoreplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6quick3dextrasplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6quick3dinputplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6quick3dlogicplugin*.cmake
%{_libdir}/cmake/Qt6Qml/QmlPlugins/Qt6quick3drenderplugin*.cmake
%{qt6dir}/metatypes/qt63danimation_metatypes.json
%{qt6dir}/metatypes/qt63dcore_metatypes.json
%{qt6dir}/metatypes/qt63dextras_metatypes.json
%{qt6dir}/metatypes/qt63dinput_metatypes.json
%{qt6dir}/metatypes/qt63dlogic_metatypes.json
%{qt6dir}/metatypes/qt63dquick_metatypes.json
%{qt6dir}/metatypes/qt63dquickanimation_metatypes.json
%{qt6dir}/metatypes/qt63dquickextras_metatypes.json
%{qt6dir}/metatypes/qt63dquickinput_metatypes.json
%{qt6dir}/metatypes/qt63dquicklogic_metatypes.json
%{qt6dir}/metatypes/qt63dquickrender_metatypes.json
%{qt6dir}/metatypes/qt63dquickscene2d_metatypes.json
%{qt6dir}/metatypes/qt63dquickscene3d_metatypes.json
%{qt6dir}/metatypes/qt63drender_metatypes.json
%{qt6dir}/mkspecs/modules/qt_lib_3danimation.pri
%{qt6dir}/mkspecs/modules/qt_lib_3danimation_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dcore.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dcore_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dextras.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dextras_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dinput.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dinput_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dlogic.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dlogic_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickanimation.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickanimation_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickextras.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickextras_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickinput.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickinput_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquicklogic.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquicklogic_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquick.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquick_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickrender.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickrender_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickscene2d.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickscene2d_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickscene3d.pri
%{qt6dir}/mkspecs/modules/qt_lib_3dquickscene3d_private.pri
%{qt6dir}/mkspecs/modules/qt_lib_3drender.pri
%{qt6dir}/mkspecs/modules/qt_lib_3drender_private.pri
%{qt6dir}/modules/3DAnimation.json
%{qt6dir}/modules/3DCore.json
%{qt6dir}/modules/3DExtras.json
%{qt6dir}/modules/3DInput.json
%{qt6dir}/modules/3DLogic.json
%{qt6dir}/modules/3DQuick.json
%{qt6dir}/modules/3DQuickAnimation.json
%{qt6dir}/modules/3DQuickExtras.json
%{qt6dir}/modules/3DQuickInput.json
%{qt6dir}/modules/3DQuickLogic.json
%{qt6dir}/modules/3DQuickRender.json
%{qt6dir}/modules/3DQuickScene2D.json
%{qt6dir}/modules/3DQuickScene3D.json
%{qt6dir}/modules/3DRender.json

%if %{with doc}
%files -n Qt63D-doc
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qt3d

%files -n Qt63D-doc-qch
%defattr(644,root,root,755)
%{_docdir}/qt6-doc/qt3d.qch
%endif

%files -n Qt63D-examples
%defattr(644,root,root,755)
%{_examplesdir}/%{name}
