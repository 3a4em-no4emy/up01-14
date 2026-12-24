plugins {
    id("com.android.application")
    id("org.jetbrains.kotlin.android")
}

// Версия берётся из mobile/VERSION — единый источник правды
val appVersion: String = rootProject.file("VERSION").let { f ->
    if (f.exists()) f.readLines().firstOrNull()?.trim().orEmpty().ifEmpty { "v0.0.0_dev" }
    else "v0.0.0_dev"
}

android {
    namespace = "com.example.up0114"
    compileSdk = 34

    defaultConfig {
        applicationId = "com.example.up0114"
        minSdk = 24
        targetSdk = 34
        versionCode = 1
        versionName = appVersion
    }

    buildTypes {
        release {
            isMinifyEnabled = false
        }
    }

    compileOptions {
        sourceCompatibility = JavaVersion.VERSION_17
        targetCompatibility = JavaVersion.VERSION_17
    }

    kotlinOptions { jvmTarget = "17" }

    buildFeatures {
        viewBinding = true
        buildConfig = true
    }
}

dependencies {
    implementation("androidx.core:core-ktx:1.12.0")
    implementation("androidx.appcompat:appcompat:1.6.1")
    implementation("com.google.android.material:material:1.11.0")
    implementation("androidx.constraintlayout:constraintlayout:2.1.4")
    implementation("androidx.camera:camera-core:1.3.1")
    implementation("androidx.camera:camera-camera2:1.3.1")
    implementation("androidx.camera:camera-lifecycle:1.3.1")
    implementation("androidx.camera:camera-view:1.3.1")
    implementation("com.google.mlkit:barcode-scanning:17.2.0")
}