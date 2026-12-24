package com.example.up0114

import android.content.Context
import java.io.File

/**
 * Файл истории: filesDir/history.txt.
 * При запуске читается, при изменении перезаписывается.
 */
class HistoryRepository(context: Context) {
    private val file = File(context.filesDir, "history.txt")
    private val lines = mutableListOf<String>()

    init {
        load()
    }

    private fun load() {
        lines.clear()
        if (file.exists()) {
            file.forEachLine { line ->
                if (line.isNotBlank()) lines.add(line)
            }
        }
    }

    private fun save() {
        file.writeText(if (lines.isEmpty()) "" else lines.joinToString("\n") + "\n")
    }

    fun getAll(): List<String> = lines.toList()

    fun add(line: String) {
        lines.add(line)
        save()
    }

    fun clear() {
        lines.clear()
        save()
    }

    fun reload() {
        load()
    }

    fun replaceAll(newLines: List<String>) {
        lines.clear()
        lines.addAll(newLines)
        save()
    }
}