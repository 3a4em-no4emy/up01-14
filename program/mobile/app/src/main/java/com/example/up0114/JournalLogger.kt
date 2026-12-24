package com.example.up0114

import android.content.Context
import java.io.File

/**
 * Журнал: filesDir/journal.txt.
 * Формат строки: [LEVEL] сообщение. Файл дописывается.
 */
class JournalLogger(context: Context) {
    private val file = File(context.filesDir, "journal.txt")

    fun info(message: String) = log("INFO", message)
    fun error(message: String) = log("ERROR", message)

    fun readAll(): String = if (file.exists()) file.readText() else ""

    private fun log(level: String, message: String) {
        file.appendText("[$level] $message\n")
    }

    fun replaceAll(newLines: List<String>) {
        file.writeText(
            if (newLines.isEmpty()) "" else newLines.joinToString("\n") + "\n"
        )
    }
}