# 📊 R Integration for MARKO - تكامل مع R للتحليل المتقدم
import subprocess
import os
import pandas as pd
import numpy as np
import json
from datetime import datetime
import tempfile

class RIntegration:
    """نظام تكامل مع R للتحليل الإحصائي المتقدم"""
    
    def __init__(self):
        self.r_installed = self.check_r_installation()
        self.r_scripts_path = "r_scripts"
        
        # إنشاء مجلدات R إذا لم تكن موجودة
        os.makedirs(self.r_scripts_path, exist_ok=True)
        os.makedirs(os.path.join(self.r_scripts_path, "analysis"), exist_ok=True)
        os.makedirs(os.path.join(self.r_scripts_path, "models"), exist_ok=True)
        os.makedirs(os.path.join(self.r_scripts_path, "visualizations"), exist_ok=True)
        
        # إنشاء مكتبة R افتراضية إذا لم تكن موجودة
        self.setup_r_environment()
        
        print(f"🤖 R Integration System initialized: {'✅ Ready' if self.r_installed else '❌ R not found'}")
    
    def check_r_installation(self):
        """التحقق من تثبيت R"""
        try:
            # التحقق من وجود R في النظام
            result = subprocess.run(["R", "--version"], 
                                  capture_output=True, 
                                  text=True, 
                                  shell=True)
            if result.returncode == 0:
                print(f"✅ R installed: {result.stdout.split()[2]}")
                return True
            else:
                print("⚠️ R not found in PATH, trying alternative methods...")
                return self.check_r_alternative()
        except:
            return self.check_r_alternative()
    
    def check_r_alternative(self):
        """التحقق من R بطرق بديلة"""
        # التحقق من المسارات الشائعة لـ R على Windows
        common_paths = [
            "C:\\Program Files\\R\\R-4.3.2\\bin\\R.exe",
            "C:\\Program Files\\R\\R-4.3.1\\bin\\R.exe",
            "C:\\Program Files\\R\\R-4.3.0\\bin\\R.exe",
            "C:\\Program Files\\R\\R-4.2.3\\bin\\R.exe",
            "C:\\Program Files\\R\\R-4.2.2\\bin\\R.exe"
        ]
        
        for path in common_paths:
            if os.path.exists(path):
                print(f"✅ Found R at: {path}")
                self.r_path = path
                return True
        
        print("❌ R not found. Please install R from: https://cran.r-project.org/")
        return False
    
    def setup_r_environment(self):
        """إعداد بيئة R الأساسية"""
        # إنشاء ملف Rprofile لتهيئة R
        rprofile_content = '''
# R Profile for MARKO Assistant
.libPaths(c(.libPaths(), "./r_library"))

# تعيين اللغة العربية
Sys.setlocale("LC_CTYPE", "arabic")

# تعيين options
options(scipen = 999)
options(stringsAsFactors = FALSE)
options(encoding = "UTF-8")

cat("🤖 R Environment for MARKO Assistant - Ready\\n")
'''
        
        with open(os.path.join(self.r_scripts_path, ".Rprofile"), "w", encoding="utf-8") as f:
            f.write(rprofile_content)
        
        # إنشاء مكتبة R محلية
        os.makedirs("r_library", exist_ok=True)
        
        # إنشاء ملف تثبيت الحزم الأساسية
        self.create_basic_r_scripts()
    
    def create_basic_r_scripts(self):
        """إنشاء سكريبتات R الأساسية"""
        # 1. سكريبت التحليل الإحصائي
        stats_script = '''
# التحليل الإحصائي في R
statistical_analysis <- function(data_path, output_path) {
    # تحميل المكتبات
    library(dplyr)
    library(tidyr)
    library(ggplot2)
    
    # قراءة البيانات
    if (grepl("\\.csv$", data_path)) {
        data <- read.csv(data_path, encoding = "UTF-8")
    } else if (grepl("\\.xlsx$", data_path)) {
        library(readxl)
        data <- read_excel(data_path)
    }
    
    cat("📊 بدء التحليل الإحصائي...\\n")
    cat("عدد الصفوف:", nrow(data), "\\n")
    cat("عدد الأعمدة:", ncol(data), "\\n")
    
    # التحليل الإحصائي الأساسي
    results <- list()
    
    # الأعمدة الرقمية
    numeric_cols <- sapply(data, is.numeric)
    if (sum(numeric_cols) > 0) {
        numeric_data <- data[, numeric_cols]
        
        results$descriptive_stats <- as.data.frame(t(apply(numeric_data, 2, function(x) {
            c(
                Mean = mean(x, na.rm = TRUE),
                Median = median(x, na.rm = TRUE),
                SD = sd(x, na.rm = TRUE),
                Min = min(x, na.rm = TRUE),
                Max = max(x, na.rm = TRUE),
                N = length(na.omit(x)),
                NA_Count = sum(is.na(x))
            )
        })))
        
        # تحليل الارتباط
        if (ncol(numeric_data) > 1) {
            results$correlation_matrix <- cor(numeric_data, use = "complete.obs")
        }
    }
    
    # تحليل القيم المفقودة
    results$missing_analysis <- data.frame(
        Column = names(data),
        Missing_Count = colSums(is.na(data)),
        Missing_Percentage = round(colSums(is.na(data)) / nrow(data) * 100, 2)
    )
    
    # حفظ النتائج
    saveRDS(results, file = output_path)
    cat("✅ تم حفظ نتائج التحليل في:", output_path, "\\n")
    
    return(results)
}

# استدعاء الدالة إذا كان السكريبت يعمل مباشرة
args <- commandArgs(trailingOnly = TRUE)
if (length(args) == 2) {
    statistical_analysis(args[1], args[2])
}
'''
        
        with open(os.path.join(self.r_scripts_path, "analysis", "statistical_analysis.R"), "w", encoding="utf-8") as f:
            f.write(stats_script)
        
        # 2. سكريبت إنشاء الرسوم البيانية
        viz_script = '''
# إنشاء الرسوم البيانية في R
create_visualizations <- function(data_path, output_dir) {
    # تحميل المكتبات
    library(ggplot2)
    library(plotly)
    library(htmlwidgets)
    
    # قراءة البيانات
    if (grepl("\\.csv$", data_path)) {
        data <- read.csv(data_path, encoding = "UTF-8")
    } else if (grepl("\\.xlsx$", data_path)) {
        library(readxl)
        data <- read_excel(data_path)
    }
    
    cat("📈 بدء إنشاء الرسوم البيانية...\\n")
    
    # إنشاء مجلد الإخراج
    dir.create(output_dir, showWarnings = FALSE, recursive = TRUE)
    
    plots <- list()
    
    # الأعمدة الرقمية
    numeric_cols <- sapply(data, is.numeric)
    
    if (sum(numeric_cols) > 0) {
        numeric_data <- data[, numeric_cols]
        
        # 1. Histogram للعمود الأول الرقمي
        if (ncol(numeric_data) >= 1) {
            col_name <- names(numeric_data)[1]
            p1 <- ggplot(data, aes_string(x = col_name)) +
                geom_histogram(fill = "steelblue", color = "white", bins = 30) +
                labs(title = paste("Histogram of", col_name),
                     x = col_name, y = "Frequency") +
                theme_minimal()
            
            hist_path <- file.path(output_dir, "histogram.png")
            ggsave(hist_path, p1, width = 10, height = 6)
            plots$histogram <- hist_path
            cat("✅ Created histogram:", hist_path, "\\n")
        }
        
        # 2. Box plot للعمود الأول الرقمي
        if (ncol(numeric_data) >= 1) {
            col_name <- names(numeric_data)[1]
            p2 <- ggplot(data, aes_string(y = col_name)) +
                geom_boxplot(fill = "lightgreen", color = "darkgreen") +
                labs(title = paste("Box Plot of", col_name),
                     y = col_name) +
                theme_minimal()
            
            box_path <- file.path(output_dir, "boxplot.png")
            ggsave(box_path, p2, width = 8, height = 6)
            plots$boxplot <- box_path
            cat("✅ Created box plot:", box_path, "\\n")
        }
        
        # 3. Scatter plot إذا كان هناك عمودين رقميين
        if (ncol(numeric_data) >= 2) {
            col1 <- names(numeric_data)[1]
            col2 <- names(numeric_data)[2]
            p3 <- ggplot(data, aes_string(x = col1, y = col2)) +
                geom_point(color = "coral", alpha = 0.7) +
                geom_smooth(method = "lm", color = "blue") +
                labs(title = paste("Scatter Plot:", col1, "vs", col2),
                     x = col1, y = col2) +
                theme_minimal()
            
            scatter_path <- file.path(output_dir, "scatter_plot.png")
            ggsave(scatter_path, p3, width = 10, height = 6)
            plots$scatter_plot <- scatter_path
            cat("✅ Created scatter plot:", scatter_path, "\\n")
        }
        
        # 4. Correlation heatmap
        if (ncol(numeric_data) > 1) {
            cor_matrix <- cor(numeric_data, use = "complete.obs")
            
            library(reshape2)
            melted_cormat <- melt(cor_matrix)
            
            p4 <- ggplot(melted_cormat, aes(Var1, Var2, fill = value)) +
                geom_tile() +
                scale_fill_gradient2(low = "blue", high = "red", mid = "white", 
                                   midpoint = 0, limit = c(-1, 1)) +
                theme_minimal() +
                theme(axis.text.x = element_text(angle = 45, vjust = 1, hjust = 1)) +
                coord_fixed() +
                labs(title = "Correlation Heatmap", x = "", y = "", fill = "Correlation")
            
            corr_path <- file.path(output_dir, "correlation_heatmap.png")
            ggsave(corr_path, p4, width = 10, height = 8)
            plots$correlation_heatmap <- corr_path
            cat("✅ Created correlation heatmap:", corr_path, "\\n")
        }
    }
    
    # 5. Plotly interactive plot
    if (ncol(numeric_data) >= 2) {
        col1 <- names(numeric_data)[1]
        col2 <- names(numeric_data)[2]
        
        p5 <- plot_ly(data, x = ~get(col1), y = ~get(col2),
                     type = "scatter", mode = "markers",
                     marker = list(size = 10, color = "rgba(255, 100, 100, 0.7)"),
                     text = ~paste(col1, ":", get(col1), "<br>", col2, ":", get(col2))) %>%
            layout(title = paste("Interactive Plot:", col1, "vs", col2),
                   xaxis = list(title = col1),
                   yaxis = list(title = col2))
        
        plotly_path <- file.path(output_dir, "interactive_plot.html")
        saveWidget(p5, plotly_path)
        plots$interactive_plot <- plotly_path
        cat("✅ Created interactive plot:", plotly_path, "\\n")
    }
    
    cat("📊 تم إنشاء", length(plots), "رسوم بيانية\\n")
    return(plots)
}

# استدعاء الدالة إذا كان السكريبت يعمل مباشرة
args <- commandArgs(trailingOnly = TRUE)
if (length(args) == 2) {
    create_visualizations(args[1], args[2])
}
'''
        
        with open(os.path.join(self.r_scripts_path, "visualizations", "create_visualizations.R"), "w", encoding="utf-8") as f:
            f.write(viz_script)
        
        # 3. سكريبت تعلم الآلة
        ml_script = '''
# نماذج تعلم الآلة في R
machine_learning_analysis <- function(data_path, output_dir) {
    # تحميل المكتبات
    library(caret)
    library(randomForest)
    library(e1071)
    library(xgboost)
    
    # قراءة البيانات
    if (grepl("\\.csv$", data_path)) {
        data <- read.csv(data_path, encoding = "UTF-8")
    } else if (grepl("\\.xlsx$", data_path)) {
        library(readxl)
        data <- read_excel(data_path)
    }
    
    cat("🤖 بدء تحليل تعلم الآلة...\\n")
    
    # إنشاء مجلد الإخراج
    dir.create(output_dir, showWarnings = FALSE, recursive = TRUE)
    
    results <- list()
    
    # الأعمدة الرقمية
    numeric_cols <- sapply(data, is.numeric)
    
    if (sum(numeric_cols) > 1) {
        numeric_data <- data[, numeric_cols]
        
        # إزالة الأعمدة مع قيم مفقودة كثيرة
        na_percent <- colMeans(is.na(numeric_data))
        cols_to_keep <- na_percent < 0.5
        numeric_data <- numeric_data[, cols_to_keep]
        
        # استبدال القيم المفقودة بالمتوسط
        for (col in names(numeric_data)) {
            if (any(is.na(numeric_data[[col]]))) {
                numeric_data[[col]][is.na(numeric_data[[col]])] <- mean(numeric_data[[col]], na.rm = TRUE)
            }
        }
        
        # تقسيم البيانات (إذا كان هناك عمود يمكن التنبؤ به)
        if (ncol(numeric_data) > 1) {
            # استخدام العمود الأخير كهدف (لأغراض العرض)
            target_col <- names(numeric_data)[ncol(numeric_data)]
            features <- numeric_data[, -ncol(numeric_data)]
            target <- numeric_data[, ncol(numeric_data)]
            
            cat("🎯 Target variable:", target_col, "\\n")
            cat("📊 Features:", ncol(features), "\\n")
            
            # تقسيم البيانات
            set.seed(42)
            train_index <- createDataPartition(target, p = 0.8, list = FALSE)
            train_features <- features[train_index, ]
            test_features <- features[-train_index, ]
            train_target <- target[train_index]
            test_target <- target[-train_index]
            
            # 1. نموذج Random Forest
            cat("🌲 تدريب نموذج Random Forest...\\n")
            rf_model <- randomForest(train_features, train_target, ntree = 100)
            rf_predictions <- predict(rf_model, test_features)
            rf_rmse <- sqrt(mean((rf_predictions - test_target)^2))
            
            results$random_forest <- list(
                model = rf_model,
                rmse = rf_rmse,
                predictions = rf_predictions
            )
            
            cat("✅ Random Forest RMSE:", rf_rmse, "\\n")
            
            # 2. نموذج XGBoost
            cat("🚀 تدريب نموذج XGBoost...\\n")
            dtrain <- xgb.DMatrix(data = as.matrix(train_features), label = train_target)
            dtest <- xgb.DMatrix(data = as.matrix(test_features), label = test_target)
            
            params <- list(
                objective = "reg:squarederror",
                eta = 0.1,
                max_depth = 6,
                min_child_weight = 1,
                subsample = 0.8,
                colsample_bytree = 0.8
            )
            
            xgb_model <- xgb.train(params, dtrain, nrounds = 100, verbose = 0)
            xgb_predictions <- predict(xgb_model, dtest)
            xgb_rmse <- sqrt(mean((xgb_predictions - test_target)^2))
            
            results$xgboost <- list(
                model = xgb_model,
                rmse = xgb_rmse,
                predictions = xgb_predictions
            )
            
            cat("✅ XGBoost RMSE:", xgb_rmse, "\\n")
            
            # 3. أهمية الميزات
            importance_matrix <- xgb.importance(feature_names = names(features), model = xgb_model)
            
            # حفظ النتائج
            saveRDS(results, file = file.path(output_dir, "ml_results.rds"))
            write.csv(importance_matrix, file.path(output_dir, "feature_importance.csv"), row.names = FALSE)
            
            cat("💾 تم حفظ نتائج تعلم الآلة في:", output_dir, "\\n")
        } else {
            cat("⚠️ لا توجد ميزات كافية لتعلم الآلة\\n")
        }
    } else {
        cat("⚠️ لا توجد أعمدة رقمية كافية لتعلم الآلة\\n")
    }
    
    return(results)
}

# استدعاء الدالة إذا كان السكريبت يعمل مباشرة
args <- commandArgs(trailingOnly = TRUE)
if (length(args) == 2) {
    machine_learning_analysis(args[1], args[2])
}
'''
        
        with open(os.path.join(self.r_scripts_path, "models", "machine_learning.R"), "w", encoding="utf-8") as f:
            f.write(ml_script)
        
        print("✅ تم إنشاء سكريبتات R الأساسية")
    
    def run_r_script(self, script_name, args):
        """تشغيل سكريبت R"""
        if not self.r_installed:
            print("❌ R not installed. Cannot run R script.")
            return None
        
        script_path = os.path.join(self.r_scripts_path, script_name)
        
        if not os.path.exists(script_path):
            print(f"❌ R script not found: {script_path}")
            return None
        
        try:
            # بناء أمر R
            cmd = ["Rscript", "--encoding=UTF-8", script_path] + args
            
            print(f"🤖 Running R script: {script_name}")
            print(f"📝 Command: {' '.join(cmd)}")
            
            # تشغيل السكريبت
            result = subprocess.run(
                cmd,
                capture_output=True,
                text=True,
                encoding="utf-8",
                shell=True
            )
            
            if result.returncode == 0:
                print("✅ R script executed successfully")
                print(result.stdout)
                return result.stdout
            else:
                print("❌ R script failed")
                print(f"Error: {result.stderr}")
                return None
                
        except Exception as e:
            print(f"❌ Error running R script: {e}")
            return None
    
    def statistical_analysis(self, data_path):
        """التحليل الإحصائي باستخدام R"""
        output_file = tempfile.NamedTemporaryFile(delete=False, suffix=".rds").name
        
        script_path = os.path.join("analysis", "statistical_analysis.R")
        result = self.run_r_script(script_path, [data_path, output_file])
        
        if result and os.path.exists(output_file):
            try:
                # قراءة نتائج RDS في Python باستخدام rpy2
                import rpy2.robjects as ro
                from rpy2.robjects import r
                
                # تحميل ملف RDS
                r('readRDS <- function(file) base::readRDS(file)')
                r_results = r['readRDS'](output_file)
                
                # تحويل النتائج إلى Python
                results = {}
                
                # هذا مثال مبسط، في الواقع تحتاج معالجة أكثر تعقيداً
                results['status'] = 'success'
                results['output_file'] = output_file
                
                return results
                
            except:
                # إذا فشل rpy2، إرجاع مسار الملف فقط
                return {
                    'status': 'success',
                    'output_file': output_file,
                    'note': 'Results saved in RDS file'
                }
        
        return {'status': 'failed', 'error': 'R analysis failed'}
    
    def create_visualizations(self, data_path, output_dir):
        """إنشاء رسوم بيانية باستخدام R"""
        os.makedirs(output_dir, exist_ok=True)
        
        script_path = os.path.join("visualizations", "create_visualizations.R")
        result = self.run_r_script(script_path, [data_path, output_dir])
        
        if result:
            # جمع الملفات المنشأة
            plots = {}
            if os.path.exists(output_dir):
                for file in os.listdir(output_dir):
                    if file.endswith(('.png', '.html', '.pdf')):
                        plots[os.path.splitext(file)[0]] = os.path.join(output_dir, file)
            
            return {
                'status': 'success',
                'plots': plots,
                'output_dir': output_dir
            }
        
        return {'status': 'failed', 'error': 'Visualization failed'}
    
    def machine_learning(self, data_path, output_dir):
        """تحليل تعلم الآلة باستخدام R"""
        os.makedirs(output_dir, exist_ok=True)
        
        script_path = os.path.join("models", "machine_learning.R")
        result = self.run_r_script(script_path, [data_path, output_dir])
        
        if result:
            # التحقق من الملفات المنشأة
            ml_files = {}
            if os.path.exists(output_dir):
                for file in os.listdir(output_dir):
                    ml_files[os.path.splitext(file)[0]] = os.path.join(output_dir, file)
            
            return {
                'status': 'success',
                'files': ml_files,
                'output_dir': output_dir
            }
        
        return {'status': 'failed', 'error': 'Machine learning analysis failed'}
    
    def install_r_packages(self, packages):
        """تثبيت حزم R"""
        if not self.r_installed:
            print("❌ R not installed. Cannot install packages.")
            return False
        
        packages_str = '", "'.join(packages)
        install_script = f'''
        install.packages(c("{packages_str}"), 
                       lib = "./r_library",
                       repos = "https://cran.r-project.org",
                       dependencies = TRUE)
        cat("✅ Installed packages:", "{packages_str}", "\\n")
        '''
        
        # حفظ السكريبت مؤقتاً
        temp_script = tempfile.NamedTemporaryFile(delete=False, suffix=".R", mode="w", encoding="utf-8")
        temp_script.write(install_script)
        temp_script.close()
        
        try:
            cmd = ["Rscript", "--encoding=UTF-8", temp_script.name]
            result = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", shell=True)
            
            if result.returncode == 0:
                print(f"✅ Successfully installed R packages: {packages}")
                return True
            else:
                print(f"❌ Failed to install R packages: {result.stderr}")
                return False
                
        except Exception as e:
            print(f"❌ Error installing R packages: {e}")
            return False
        finally:
            os.unlink(temp_script.name)

# اختبار النظام
if __name__ == "__main__":
    print("🧪 Testing R Integration System...")
    
    r_integration = RIntegration()
    
    if r_integration.r_installed:
        # تثبيت الحزم الأساسية
        basic_packages = [
            "ggplot2", "plotly", "dplyr", "tidyr", "caret",
            "randomForest", "xgboost", "reshape2", "readxl"
        ]
        
        print("📦 Installing basic R packages...")
        r_integration.install_r_packages(basic_packages)
        
        print("\n✅ R Integration System is ready!")
        print("Available functions:")
        print("  • statistical_analysis(data_path)")
        print("  • create_visualizations(data_path, output_dir)")
        print("  • machine_learning(data_path, output_dir)")
        print("  • install_r_packages(packages_list)")
    else:
        print("❌ R Integration requires R to be installed.")
        print("📥 Please install R from: https://cran.r-project.org/")
        print("📖 Then add R to your PATH and restart the system.")
