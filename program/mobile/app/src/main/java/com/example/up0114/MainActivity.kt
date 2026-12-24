package com.example.up0114

import android.os.Bundle
import android.view.View
import androidx.appcompat.app.AlertDialog
import androidx.appcompat.app.AppCompatActivity
import androidx.core.content.ContextCompat
import com.example.up0114.databinding.ActivityMainBinding
import java.text.SimpleDateFormat
import java.util.Date
import java.util.Locale
import android.content.Intent

class MainActivity : AppCompatActivity() {
    private lateinit var binding: ActivityMainBinding
    private lateinit var historyRepo: HistoryRepository
    private lateinit var journal: JournalLogger

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        binding = ActivityMainBinding.inflate(layoutInflater)
        setContentView(binding.root)

        historyRepo = HistoryRepository(this)
        journal = JournalLogger(this)

        binding.versionText.text = BuildConfig.VERSION_NAME

        renderHistory()

        binding.calcButton.setOnClickListener { onCalculate() }
        binding.clearButton.setOnClickListener { onClear() }
        binding.journalButton.setOnClickListener { showJournalDialog() }
        binding.receiveButton.setOnClickListener {
            startActivity(Intent(this, QrScannerActivity::class.java))
        }

        journal.info("Программа запущена")
    }

    override fun onResume() {
        super.onResume()
        historyRepo.reload()
        renderHistory()
    }

    private fun onCalculate() {
        val party = binding.partyField.text.toString().trim()
        val pallets = binding.palletsField.text.toString().trim()
        val days = binding.daysField.text.toString().trim()
        val employee = binding.employeeField.text.toString().trim()

        val result = Calculator.calculate(party, pallets, days)

        binding.resultText.text = result.phrase
        binding.resultText.setTextColor(
            ContextCompat.getColor(
                this,
                if (result.ok) R.color.result_ok else R.color.result_error
            )
        )

        if (result.ok) {
            val time = SimpleDateFormat("HH:mm", Locale.getDefault()).format(Date())
            val employeePart = if (employee.isNotEmpty()) "$employee, " else ""
            val line = "$time, $employeePart$party, $pallets, $days — ${result.phrase}"

            historyRepo.add(line)
            journal.info(line)
            renderHistory()
        } else {
            val details = listOf(party, pallets, days)
                .filter { it.isNotEmpty() }
                .joinToString(", ")
            journal.error("$details — Ввод не принят")
        }
    }

    private fun onClear() {
        historyRepo.clear()
        journal.info("История очищена")
        renderHistory()
        binding.resultText.text = ""
    }

    private fun renderHistory() {
        val lines = historyRepo.getAll()
        if (lines.isEmpty()) {
            binding.historyText.text = "История пуста"
            binding.historyText.setTextColor(
                ContextCompat.getColor(this, R.color.history_empty)
            )
        } else {
            binding.historyText.text = lines.joinToString("\n")
            binding.historyText.setTextColor(
                ContextCompat.getColor(this, R.color.history_text)
            )
        }
    }

    private fun showJournalDialog() {
        val content = journal.readAll().ifEmpty { "Журнал пуст" }
        AlertDialog.Builder(this)
            .setTitle("Журнал")
            .setMessage(content)
            .setPositiveButton("Закрыть", null)
            .show()
    }
}